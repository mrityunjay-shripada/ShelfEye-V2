import { useState } from 'react'
import './App.css'

function App() {
  const [activeNav, setActiveNav] = useState('dashboard')

  return (
    <div className="app">
      <aside className="sidebar">
        <div className="logo">
          <span className="logo-icon">◆</span>
          <span className="logo-text">ShelfEye</span>
          <span className="logo-version">V2</span>
        </div>
        <nav>
          <button
            className={activeNav === 'dashboard' ? 'nav-item active' : 'nav-item'}
            onClick={() => setActiveNav('dashboard')}
          >
            Dashboard
          </button>
          <button
            className={activeNav === 'accounts' ? 'nav-item active' : 'nav-item'}
            onClick={() => setActiveNav('accounts')}
          >
            Accounts
          </button>
          <button
            className={activeNav === 'opportunities' ? 'nav-item active' : 'nav-item'}
            onClick={() => setActiveNav('opportunities')}
          >
            Opportunities
          </button>
          <button
            className={activeNav === 'knowledge' ? 'nav-item active' : 'nav-item'}
            onClick={() => setActiveNav('knowledge')}
          >
            Knowledge
          </button>
          <button
            className={activeNav === 'copilot' ? 'nav-item active' : 'nav-item'}
            onClick={() => setActiveNav('copilot')}
          >
            AI Copilot
          </button>
          <button
            className={activeNav === 'executive' ? 'nav-item active' : 'nav-item'}
            onClick={() => setActiveNav('executive')}
          >
            Executive
          </button>
        </nav>
        <div className="sidebar-footer">
          <div className="user-info">
            <div className="avatar">SE</div>
            <div>
              <div className="user-name">Sales Executive</div>
              <div className="user-role">Key Account Manager</div>
            </div>
          </div>
        </div>
      </aside>

      <main className="main">
        <header className="topbar">
          <h1>
            {activeNav === 'dashboard' && 'Commercial Dashboard'}
            {activeNav === 'accounts' && 'Accounts'}
            {activeNav === 'opportunities' && 'Opportunities'}
            {activeNav === 'knowledge' && 'Knowledge Base'}
            {activeNav === 'copilot' && 'AI Copilot'}
            {activeNav === 'executive' && 'Executive Intelligence'}
          </h1>
          <div className="topbar-actions">
            <span className="env-badge">DEV</span>
          </div>
        </header>

        <div className="content">
          {activeNav === 'dashboard' && (
            <div className="dashboard-grid">
              <div className="card metric">
                <div className="metric-label">Pipeline Value</div>
                <div className="metric-value">$24.8M</div>
                <div className="metric-delta positive">+12% vs last quarter</div>
              </div>
              <div className="card metric">
                <div className="metric-label">Weighted Pipeline</div>
                <div className="metric-value">$9.1M</div>
                <div className="metric-delta">Based on deterministic scores</div>
              </div>
              <div className="card metric">
                <div className="metric-label">At-Risk Revenue</div>
                <div className="metric-value risk">$3.4M</div>
                <div className="metric-delta negative">8 opportunities</div>
              </div>
              <div className="card metric">
                <div className="metric-label">Avg Win Probability</div>
                <div className="metric-value">47%</div>
                <div className="metric-delta">Rule-based engine v1.0</div>
              </div>

              <div className="card wide">
                <h3>Priority Opportunities</h3>
                <p className="muted">
                  Ranked by deterministic Opportunity Score (win probability × strategic fit × size × urgency).
                  Generative AI can explain any score but never calculates it.
                </p>
                <table className="data-table">
                  <thead>
                    <tr>
                      <th>Opportunity</th>
                      <th>Account</th>
                      <th>Amount</th>
                      <th>Score</th>
                      <th>Win Prob</th>
                      <th>Risk</th>
                    </tr>
                  </thead>
                  <tbody>
                    <tr>
                      <td>National Rollout – Beverage</td>
                      <td>GlobalMart Inc.</td>
                      <td>$2.4M</td>
                      <td><span className="score high">87</span></td>
                      <td>72%</td>
                      <td><span className="risk-low">Low</span></td>
                    </tr>
                    <tr>
                      <td>Category Expansion Q3</td>
                      <td>FreshCo Retail</td>
                      <td>$1.1M</td>
                      <td><span className="score medium">64</span></td>
                      <td>48%</td>
                      <td><span className="risk-med">Medium</span></td>
                    </tr>
                    <tr>
                      <td>Private Label Partnership</td>
                      <td>ValueChain Stores</td>
                      <td>$890K</td>
                      <td><span className="score low">41</span></td>
                      <td>29%</td>
                      <td><span className="risk-high">High</span></td>
                    </tr>
                  </tbody>
                </table>
              </div>
            </div>
          )}

          {activeNav === 'copilot' && (
            <div className="copilot-panel">
              <div className="card">
                <h3>AI Copilot</h3>
                <p className="muted">
                  Grounded, citation-backed, permission-aware assistance.
                  Every response includes reasoning, confidence and source citations.
                </p>
                <div className="chat-placeholder">
                  <p>Ask about an account, request a briefing, or request next-best actions…</p>
                  <textarea
                    placeholder="e.g. Generate an executive briefing for GlobalMart including competitive threats and recommended actions"
                    rows={4}
                  />
                  <button className="primary-btn" disabled>
                    Send (API integration pending)
                  </button>
                </div>
              </div>
            </div>
          )}

          {(activeNav === 'accounts' || activeNav === 'opportunities' || activeNav === 'knowledge' || activeNav === 'executive') && (
            <div className="card">
              <h3>{activeNav.charAt(0).toUpperCase() + activeNav.slice(1)} Module</h3>
              <p className="muted">
                Full implementation of this bounded context is part of Phase 1–2.
                The API contracts and domain model are already defined.
              </p>
            </div>
          )}
        </div>
      </main>
    </div>
  )
}

export default App
