import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import "./styles.css";

function App() {
  return (
    <main className="layout">
      <header className="header">
        <span className="brand-mark" aria-hidden="true">O</span>
        <div>
          <p className="brand">Open Agentic Banking</p>
          <p className="subtitle">External channel · Technical preview</p>
        </div>
      </header>
      <section className="assistant" aria-labelledby="assistant-title">
        <div className="panel-heading">
          <h1 id="assistant-title">External assistant</h1>
          <span className="status">Not connected</span>
        </div>
        <div className="content">
          <h2>Banking capabilities are not available yet</h2>
          <p>This preview verifies the external channel shell only. Secure
             authentication, consent and authorized account inquiries will be
             implemented and tested in future increments.</p>
          <p className="warning">Do not enter personal or banking information.
             No financial service, AI model or transaction endpoint is connected.</p>
        </div>
        <footer className="composer">
          <label htmlFor="message">Message</label>
          <div className="composer-row">
            <input id="message" disabled placeholder="Messaging is unavailable" />
            <button type="button" disabled>Send</button>
          </div>
        </footer>
      </section>
      <p className="disclosure">Independent educational project. No real banking operations.</p>
    </main>
  );
}

const root = document.getElementById("root");
if (!root) throw new Error("Application root is missing.");
createRoot(root).render(
  <StrictMode>
    <App />
  </StrictMode>,
);
