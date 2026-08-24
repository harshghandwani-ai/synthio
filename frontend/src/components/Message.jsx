import { Bot, User } from 'lucide-react';

export default function Message({ type, content }) {
  return (
    <div className={`message ${type}`}>
      <div style={{display: 'flex', alignItems: 'center', gap: '0.5rem', marginBottom: '0.25rem', padding: '0 0.5rem'}}>
        {type === 'user' ? <User size={14} /> : <Bot size={14} />}
        <span style={{fontSize: '0.75rem', opacity: 0.7, textTransform: 'uppercase'}}>
          {type === 'user' ? 'You' : 'Agent'}
        </span>
      </div>
      <div className="message-bubble">
        {content}
      </div>
    </div>
  );
}
