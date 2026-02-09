import React from 'react';
import { Bar, Line, Pie } from 'react-chartjs-2';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  LineElement,
  PointElement,
  ArcElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js';

ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  LineElement,
  PointElement,
  ArcElement,
  Title,
  Tooltip,
  Legend
);

const Charts = ({ data }) => {
  if (!data || data.length === 0) {
    return <div>No data available for charts</div>;
  }

  // Prepare data for charts
  const types = [...new Set(data.map(item => item.type))];
  const typeCounts = types.map(type => data.filter(item => item.type === type).length);

  const flowrates = data.map(item => item.flowrate || 0).filter(val => val > 0);
  const pressures = data.map(item => item.pressure || 0).filter(val => val > 0);
  const temperatures = data.map(item => item.temperature || 0).filter(val => val > 0);

  const barData = {
    labels: types,
    datasets: [
      {
        label: 'Equipment Count by Type',
        data: typeCounts,
        backgroundColor: 'rgba(75, 192, 192, 0.6)',
        borderColor: 'rgba(75, 192, 192, 1)',
        borderWidth: 1,
      },
    ],
  };

  const lineData = {
    labels: data.map((_, index) => `Equipment ${index + 1}`),
    datasets: [
      {
        label: 'Flowrate',
        data: data.map(item => item.flowrate || 0),
        borderColor: 'rgba(255, 99, 132, 1)',
        backgroundColor: 'rgba(255, 99, 132, 0.2)',
        fill: false,
      },
      {
        label: 'Pressure',
        data: data.map(item => item.pressure || 0),
        borderColor: 'rgba(54, 162, 235, 1)',
        backgroundColor: 'rgba(54, 162, 235, 0.2)',
        fill: false,
      },
      {
        label: 'Temperature',
        data: data.map(item => item.temperature || 0),
        borderColor: 'rgba(255, 205, 86, 1)',
        backgroundColor: 'rgba(255, 205, 86, 0.2)',
        fill: false,
      },
    ],
  };

  const pieData = {
    labels: types,
    datasets: [
      {
        data: typeCounts,
        backgroundColor: [
          'rgba(255, 99, 132, 0.6)',
          'rgba(54, 162, 235, 0.6)',
          'rgba(255, 205, 86, 0.6)',
          'rgba(75, 192, 192, 0.6)',
          'rgba(153, 102, 255, 0.6)',
        ],
        borderColor: [
          'rgba(255, 99, 132, 1)',
          'rgba(54, 162, 235, 1)',
          'rgba(255, 205, 86, 1)',
          'rgba(75, 192, 192, 1)',
          'rgba(153, 102, 255, 1)',
        ],
        borderWidth: 1,
      },
    ],
  };

  return (
    <div className="charts">
      <h3>Data Visualization</h3>
      <div className="chart-container">
        <div className="chart">
          <h4>Equipment Types Distribution</h4>
          <Bar data={barData} />
        </div>
        <div className="chart">
          <h4>Parameters Trends</h4>
          <Line data={lineData} />
        </div>
        <div className="chart">
          <h4>Equipment Types Pie Chart</h4>
          <Pie data={pieData} />
        </div>
      </div>
    </div>
  );
};

export default Charts;
