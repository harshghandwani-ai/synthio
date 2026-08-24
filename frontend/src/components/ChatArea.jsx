import { useRef, useEffect } from 'react';
import { Database, Bot, Send } from 'lucide-react';
import Message from './Message';

export default function ChatArea({ messages, isLoading, input, setInput, handleSubmit }) {
  const messagesEndRef = useRef(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, isLoading]);

  return (
    <div className="glass-panel chat-section">
      <div className="header">
        <div style={{background: 'rgba(59, 130, 246, 0.2)', padding: '0.5rem', borderRadius: '0.5rem'}}>
          <Database size={24} color="#3b82f6" />
        </div>
        <h1>Synthio Data Agent</h1>
      </div>

      <div className="messages-container">
        {messages.length === 0 && (
          <div style={{textAlign: 'center', color: 'var(--text-muted)', marginTop: '2rem'}}>
            <Bot size={48} style={{opacity: 0.5, marginBottom: '1rem'}} />
            <h2>Hello! I'm your data assistant.</h2>
            <p>Ask me anything about your pharmaceutical data.</p>
          </div>
        )}
        
        {messages.map((msg, idx) => (
          <Message key={idx} type={msg.type} content={msg.content} />
        ))}
        
        {isLoading && (
          <div className="message agent">
            <div className="message-bubble">
              <div className="loading-dots">
                <div className="dot"></div>
                <div className="dot"></div>
                <div className="dot"></div>
              </div>
            </div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>

      <form onSubmit={handleSubmit} className="input-area">
        <div className="input-wrapper">
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Ask a question about the data..."
            disabled={isLoading}
          />
        </div>
        <button type="submit" disabled={!input.trim() || isLoading}>
          <Send size={20} />
        </button>
      </form>
    </div>
  );
}
