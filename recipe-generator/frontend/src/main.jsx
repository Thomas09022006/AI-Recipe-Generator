import React from 'react';
import ReactDOM from 'react-dom/client';
import './styles.css';

function App() {
  return (
    <main className="app-shell">
      <section className="intro-panel">
        <p className="eyebrow">AI Recipe Generator</p>
        <h1>Smart Cooking Assistant</h1>
        <p>
          Frontend scaffold is ready. Authentication, search, recipes, favorites,
          and assistant pages will be added in later steps.
        </p>
      </section>
    </main>
  );
}

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
);
