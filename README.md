# Chemical Equipment Parameter Visualizer

A hybrid web and desktop application for visualizing chemical equipment parameters. The application allows users to upload CSV files containing equipment data and provides data analysis, summary statistics, and visualizations.

## Features

- CSV file upload for equipment data
- Data summary with statistics (averages, counts, distributions)
- Interactive visualizations (charts and graphs)
- History management (last 5 uploads)
- PDF report generation
- Basic authentication
- Both web (React) and desktop (PyQt5) interfaces

## Tech Stack

- **Backend**: Python Django + Django REST Framework
- **Web Frontend**: React.js + Chart.js
- **Desktop Frontend**: PyQt5 + Matplotlib
- **Data Processing**: Pandas
- **Database**: SQLite
- **Authentication**: Django Auth

## Project Structure

```
chemical-equipment-visualizer/
├── backend/                 # Django backend
│   ├── chemical_equipment/  # Main Django project
│   └── equipment/           # Equipment app
├── web-frontend/            # React web application
│   └── src/
│       └── components/      # React components
├── desktop-frontend/        # PyQt5 desktop application
├── sample_equipment_data.csv # Sample data file
└── README.md
```

## Setup Instructions

### Prerequisites

- Python 3.8+
- Node.js 14+
- pip
- virtualenv

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create and activate virtual environment:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. Install Python dependencies:
   ```bash
   pip install django djangorestframework pandas matplotlib pyqt5 reportlab django-cors-headers
   ```

4. Run database migrations:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. Create superuser (optional, for admin access):
   ```bash
   python manage.py createsuperuser
   ```

6. Start the Django server:
   ```bash
   python manage.py runserver
   ```

The backend API will be available at `http://localhost:8000`

### Web Frontend Setup

1. Navigate to the web frontend directory:
   ```bash
   cd web-frontend
   ```

2. Install Node.js dependencies:
   ```bash
   npm install
   ```

3. Start the React development server:
   ```bash
   npm start
   ```

The web application will be available at `http://localhost:3000`

### Desktop Frontend Setup

1. Ensure Python dependencies are installed (from backend setup)

2. Navigate to the desktop frontend directory:
   ```bash
   cd desktop-frontend
   ```

3. Run the PyQt5 application:
   ```bash
   python main.py
   ```

## Usage

### Web Application

1. Open `http://localhost:3000` in your browser
2. Click "Upload CSV File" and select a CSV file with equipment data
3. View the data table, summary statistics, and charts

### Desktop Application

1. Run `python main.py` from the desktop-frontend directory
2. Click "Upload CSV File" in the application
3. Select a CSV file with equipment data
4. View data in the tabs: Data Table, Summary, and Charts

### CSV File Format

The CSV file should have the following columns:
- Equipment Name
- Type
- Flowrate (optional)
- Pressure (optional)
- Temperature (optional)

Example:
```
Equipment Name,Type,Flowrate,Pressure,Temperature
Pump A,Pump,150.5,2.1,25.3
Valve B,Valve,,1.5,20.0
Tank C,Tank,,,22.5
```

## API Endpoints

- `POST /api/upload/` - Upload CSV file
- `GET /api/summary/` - Get data summary
- `GET /api/history/` - Get upload history
- `GET /api/report/` - Generate PDF report

## Authentication

Basic authentication is implemented. To access protected endpoints:

1. Create a user account via Django admin or API
2. Use HTTP Basic Auth with username/password

## Development

### Running Tests

Backend tests:
```bash
cd backend
python manage.py test
```

Web frontend tests:
```bash
cd web-frontend
npm test
```

### Building for Production

Web frontend:
```bash
cd web-frontend
npm run build
```

## Deployment

### Web Application

1. Build the React app for production
2. Serve static files
3. Deploy Django backend to a server (Heroku, AWS, etc.)

### Desktop Application

1. Use PyInstaller to create executable:
   ```bash
   pip install pyinstaller
   pyinstaller --onefile main.py
   ```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make changes and test
4. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For questions or issues, please open an issue on GitHub.
