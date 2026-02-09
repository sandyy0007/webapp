import sys
import os
import time
import subprocess
import pandas as pd
import matplotlib.pyplot as plt
import requests

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QFileDialog, QTableWidget, QTableWidgetItem,
    QTabWidget, QLabel, QProgressBar, QMessageBox
)
from PyQt5.QtCore import Qt, QThread, pyqtSignal
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas


# ---------------- BACKEND MANAGEMENT ---------------- #

BACKEND_URL = "http://localhost:8000"
UPLOAD_URL = f"{BACKEND_URL}/api/upload/"
BACKEND_DIR = os.path.abspath("../backend")


def start_backend():
    subprocess.Popen(
        ["python", "manage.py", "runserver"],
        cwd=BACKEND_DIR,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )


def wait_for_backend(timeout=10):
    for _ in range(timeout):
        try:
            requests.get(BACKEND_URL, timeout=1)
            return True
        except requests.RequestException:
            time.sleep(1)
    return False


# ---------------- UPLOAD THREAD ---------------- #

class UploadThread(QThread):
    finished = pyqtSignal(dict)
    error = pyqtSignal(str)

    def __init__(self, file_path):
        super().__init__()
        self.file_path = file_path

    def run(self):
        try:
            with open(self.file_path, 'rb') as f:
                response = requests.post(
                    UPLOAD_URL,
                    files={'file': f},
                    timeout=10
                )
                response.raise_for_status()
                self.finished.emit(response.json())
        except Exception as e:
            self.error.emit(str(e))


# ---------------- MAIN WINDOW ---------------- #

class ChemicalEquipmentVisualizer(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Chemical Equipment Parameter Visualizer")
        self.setGeometry(100, 100, 1200, 800)

        # Start backend
        start_backend()
        if not wait_for_backend():
            QMessageBox.critical(self, "Backend Error", "Backend start nahi hua")
            sys.exit(1)

        self.data = []
        self.summary = {}

        self.init_ui()

    # ---------------- UI ---------------- #

    def init_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        top = QHBoxLayout()
        self.upload_btn = QPushButton("Upload CSV File")
        self.upload_btn.clicked.connect(self.upload_file)
        top.addWidget(self.upload_btn)

        self.progress = QProgressBar()
        self.progress.setVisible(False)
        top.addWidget(self.progress)

        layout.addLayout(top)

        self.tabs = QTabWidget()
        layout.addWidget(self.tabs)

        # Table tab
        self.table = QTableWidget()
        table_tab = QWidget()
        t_layout = QVBoxLayout(table_tab)
        t_layout.addWidget(self.table)
        self.tabs.addTab(table_tab, "Data")

        # Summary tab
        self.summary_label = QLabel("No data uploaded.")
        summary_tab = QWidget()
        s_layout = QVBoxLayout(summary_tab)
        s_layout.addWidget(self.summary_label)
        self.tabs.addTab(summary_tab, "Summary")

        # Charts tab
        self.figure = plt.Figure(figsize=(10, 8))
        self.canvas = FigureCanvas(self.figure)
        chart_tab = QWidget()
        c_layout = QVBoxLayout(chart_tab)
        c_layout.addWidget(self.canvas)
        self.tabs.addTab(chart_tab, "Charts")

    # ---------------- UPLOAD ---------------- #

    def upload_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select CSV", "", "CSV Files (*.csv)"
        )

        if not file_path:
            return

        self.upload_btn.setEnabled(False)
        self.progress.setVisible(True)

        self.thread = UploadThread(file_path)
        self.thread.finished.connect(self.upload_success)
        self.thread.error.connect(self.upload_error)
        self.thread.start()

    def upload_success(self, result):
        self.upload_btn.setEnabled(True)
        self.progress.setVisible(False)

        self.data = result.get("data", [])
        self.summary = result.get("summary", {})

        self.populate_table()
        self.update_summary()
        self.draw_charts()

        QMessageBox.information(self, "Success", "Upload successful")

    def upload_error(self, msg):
        self.upload_btn.setEnabled(True)
        self.progress.setVisible(False)
        QMessageBox.critical(self, "Upload Failed", msg)

    # ---------------- TABLE ---------------- #

    def populate_table(self):
        if not self.data:
            return

        headers = list(self.data[0].keys())
        self.table.setRowCount(len(self.data))
        self.table.setColumnCount(len(headers))
        self.table.setHorizontalHeaderLabels(headers)

        for r, row in enumerate(self.data):
            for c, key in enumerate(headers):
                self.table.setItem(
                    r, c, QTableWidgetItem(str(row.get(key, "")))
                )

    # ---------------- SUMMARY ---------------- #

    def update_summary(self):
        s = self.summary
        text = (
            f"Total Equipment: {s.get('total_count', 0)}\n"
            f"Avg Flowrate: {s.get('avg_flowrate', 0):.2f}\n"
            f"Avg Pressure: {s.get('avg_pressure', 0):.2f}\n"
            f"Avg Temperature: {s.get('avg_temperature', 0):.2f}\n\n"
            "Equipment Types:\n"
        )

        for k, v in s.get("type_distribution", {}).items():
            text += f"{k}: {v}\n"

        self.summary_label.setText(text)

    # ---------------- CHARTS ---------------- #

    def draw_charts(self):
        if not self.data:
            return

        self.figure.clear()

        ax1 = self.figure.add_subplot(221)
        ax2 = self.figure.add_subplot(222)
        ax3 = self.figure.add_subplot(223)
        ax4 = self.figure.add_subplot(224)

        types = {}
        for d in self.data:
            t = d.get("type", "Unknown")
            types[t] = types.get(t, 0) + 1

        ax1.bar(types.keys(), types.values())
        ax1.set_title("Equipment Types")

        flow = [d.get("flowrate") for d in self.data if d.get("flowrate") is not None]
        if flow:
            ax2.hist(flow, bins=10)
            ax2.set_title("Flowrate")

        p = [d.get("pressure") for d in self.data if d.get("pressure") is not None]
        t = [d.get("temperature") for d in self.data if d.get("temperature") is not None]
        if p and t:
            ax3.scatter(p, t)
            ax3.set_title("Pressure vs Temperature")

        ax4.pie(types.values(), labels=types.keys(), autopct="%1.1f%%")
        ax4.set_title("Distribution")

        self.canvas.draw()


# ---------------- ENTRY ---------------- #

if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = ChemicalEquipmentVisualizer()
    win.show()
    sys.exit(app.exec_())
