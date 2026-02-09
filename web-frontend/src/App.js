import React, { useState } from 'react';
import axios from 'axios';
import FileUpload from './components/FileUpload';
import DataTable from './components/DataTable';
import Summary from './components/Summary';
import Charts from './components/Charts';
import './App.css';

function App() {
  const [data, setData] = useState([]);
  const [summary, setSummary] = useState({});
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleFileUpload = async (file) => {
    setLoading(true);
    setError('');

    const formData = new FormData();
    formData.append('file', file);

    try {
      const response = await axios.post('http://localhost:8000/api/upload/', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      });

      setData([]); // No data returned, but we can fetch it later if needed
      setSummary(response.data.summary);
    } catch (err) {
      setError('Failed to upload file. Please try again.');
      console.error('Upload error:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>Chemical Equipment Parameter Visualizer</h1>
      </header>
      <main className="App-main">
        <FileUpload onFileUpload={handleFileUpload} loading={loading} />
        {error && <div className="error">{error}</div>}
        {data.length > 0 && (
          <>
            <Summary summary={summary} />
            <DataTable data={data} />
            <Charts data={data} />
          </>
        )}
      </main>
    </div>
  );
}

export default App;
