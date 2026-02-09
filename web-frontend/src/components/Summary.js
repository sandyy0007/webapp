import React from 'react';

const Summary = ({ summary }) => {
  if (!summary) {
    return <div>No summary available</div>;
  }

  return (
    <div className="summary">
      <h3>Data Summary</h3>
      <div className="summary-stats">
        <div className="stat">
          <span className="stat-label">Total Equipment:</span>
          <span className="stat-value">{summary.total_count}</span>
        </div>
        <div className="stat">
          <span className="stat-label">Average Flowrate:</span>
          <span className="stat-value">{summary.average_flowrate?.toFixed(2) || 'N/A'}</span>
        </div>
        <div className="stat">
          <span className="stat-label">Average Pressure:</span>
          <span className="stat-value">{summary.average_pressure?.toFixed(2) || 'N/A'}</span>
        </div>
        <div className="stat">
          <span className="stat-label">Average Temperature:</span>
          <span className="stat-value">{summary.average_temperature?.toFixed(2) || 'N/A'}</span>
        </div>
      </div>
      <div className="type-distribution">
        <h4>Equipment Type Distribution</h4>
        <ul>
          {Object.entries(summary.type_distribution || {}).map(([type, count]) => (
            <li key={type}>{type}: {count}</li>
          ))}
        </ul>
      </div>
    </div>
  );
};

export default Summary;
