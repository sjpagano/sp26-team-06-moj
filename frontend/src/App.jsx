import { useState, useEffect } from 'react';
import JokeList from './components/JokeList';
import JokeCount from './components/JokeCount';

const API_BASE = import.meta.env.VITE_API_BASE;

function App() {
  const [jokes, setJokes] = useState([]);
  const [count, setCount] = useState(0);
  const [showJokes, setShowJokes] = useState(true);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    async function loadData() {
      try {
        const [jokesRes, countRes] = await Promise.all([
          fetch(`${API_BASE}/jokes`),
          fetch(`${API_BASE}/jokes/count`),
        ]);

        if (!jokesRes.ok) {
          throw new Error(`Jokes endpoint returned ${jokesRes.status}`);
        }
        if (!countRes.ok) {
          throw new Error(`Count endpoint returned ${countRes.status}`);
        }

        const jokesBody = await jokesRes.json();
        const countBody = await countRes.json();

        setJokes(jokesBody.data.jokes);
        setCount(countBody.data.count);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    }

    loadData();
  }, []);

  if (loading) {
    return <p>Loading jokes from the Ministry archive...</p>;
  }

  if (error) {
    return <p style={{ color: 'red' }}>Error: {error}</p>;
  }

  return (
    <div>
      <h1>Ministry of Jokes</h1>

      <JokeCount count={count} />

      <button onClick={() => setShowJokes(!showJokes)}>
        {showJokes ? 'Hide Jokes' : 'Show Jokes'}
      </button>

      {showJokes && <JokeList jokes={jokes} />}
    </div>
  );
}

export default App;