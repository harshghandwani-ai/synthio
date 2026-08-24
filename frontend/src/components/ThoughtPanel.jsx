import { BrainCircuit, Database, Code2 } from 'lucide-react';

export default function ThoughtPanel({ latestThought }) {
  return (
    <div className={`glass-panel thought-section ${latestThought ? 'active' : ''}`}>
      <div className="header" style={{borderBottom: '1px solid rgba(255,255,255,0.05)'}}>
        <BrainCircuit size={20} color="#8b5cf6" />
        <h1 style={{fontSize: '1rem'}}>Agent Thought Process</h1>
      </div>
      
      {latestThought && (
        <div className="thought-content">
          <div className="data-card">
            <h3><Database size={16} /> Tables Queried</h3>
            <div className="tag-list">
              {latestThought.tables.length > 0 ? (
                latestThought.tables.map((t, i) => <span key={i} className="tag">{t}</span>)
              ) : (
                <span className="tag" style={{background: 'rgba(255,255,255,0.1)', color: 'var(--text-muted)', border: 'none'}}>No tables identified</span>
              )}
            </div>
          </div>

          <div className="data-card">
            <h3><Code2 size={16} /> Executed SQL</h3>
            <div className="code-block">
              {latestThought.sql}
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
