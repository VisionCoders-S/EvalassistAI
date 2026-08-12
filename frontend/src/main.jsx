import React, { useEffect, useState } from 'react';
import { createRoot } from 'react-dom/client';
import './styles.css';

const apiBaseUrl = import.meta.env.VITE_API_BASE_URL ?? 'http://localhost:8000';

function App() {
  const [backendStatus, setBackendStatus] = useState('Checking backend connection...');

  useEffect(() => {
    fetch(`${apiBaseUrl}/health`)
      .then((response) => {
        if (!response.ok) {
          throw new Error(`Backend returned ${response.status}`);
        }
        return response.json();
      })
      .then((data) => setBackendStatus(`Connected: ${data.service}`))
      .catch((error) => setBackendStatus(`Connection failed: ${error.message}`));
  }, []);

  return (
    <main className="app-shell">
      <section className="card">
        <p className="eyebrow">Milestone 1 foundation</p>
        <h1>EvalAssistAI</h1>
        <p>
          A minimal React + Vite frontend connected to a Python FastAPI backend.
        </p>
        <div className="status-box">
          <strong>Backend status</strong>
          <span>{backendStatus}</span>
        </div>
      </section>
    </main>
  );
}

createRoot(document.getElementById('root')).render(<App />);
