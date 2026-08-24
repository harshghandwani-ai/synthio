import { useState } from 'react';
import ChatArea from './components/ChatArea';
import ThoughtPanel from './components/ThoughtPanel';

function App() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [threadId] = useState(() => Math.random().toString(36).substring(7));
  const [latestThought, setLatestThought] = useState(null);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!input.trim() || isLoading) return;

    const userMessage = input.trim();
    setInput('');
    setMessages(prev => [...prev, { type: 'user', content: userMessage }]);
    setIsLoading(true);

    try {
      const apiUrl = import.meta.env.DEV ? 'http://localhost:8000/chat' : '/chat';
      const response = await fetch(apiUrl, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: userMessage, thread_id: threadId }),
      });

      if (!response.ok) throw new Error('Network response was not ok');
      
      const data = await response.json();
      
      setMessages(prev => [...prev, { type: 'agent', content: data.answer }]);
      
      if (data.sql_query) {
        setLatestThought({
          sql: data.sql_query,
          tables: data.tables_used || []
        });
      }
    } catch (error) {
      console.error('Error:', error);
      setMessages(prev => [...prev, { type: 'agent', content: 'Sorry, I encountered an error while processing your request.' }]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="app-container">
      <ChatArea 
        messages={messages} 
        isLoading={isLoading} 
        input={input} 
        setInput={setInput} 
        handleSubmit={handleSubmit} 
      />
      <ThoughtPanel latestThought={latestThought} />
    </div>
  );
}

export default App;
