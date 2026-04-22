import { useState, useEffect, useCallback } from 'react';
import LoginForm from './components/LoginForm';
import RegisterForm from './components/RegisterForm';
import JokeList from './components/JokeList';
import JokeCount from './components/JokeCount';
import AdminPanel from './components/AdminPanel';

const API_BASE = import.meta.env.VITE_API_BASE;

function App() {
  const [currentUser, setCurrentUser] = useState(null);
  const [authLoading, setAuthLoading] = useState(true);
  const [showRegister, setShowRegister] = useState(false);

  const [jokes, setJokes] = useState([]);
  const [count, setCount] = useState(0);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const fetchCurrentUser = useCallback(async () => {
    try {
      const res = await fetch(`${API_BASE}/auth/me`, {
        credentials: 'include',
      });

      if (res.ok) {
        const body = await res.json();
        setCurrentUser(body.data.user);
      } else {
        setCurrentUser(null);
      }
    } catch (err) {
      console.error('Session check failed:', err);
      setCurrentUser(null);
    } finally {
      setAuthLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchCurrentUser();
  }, [fetchCurrentUser]);

  useEffect(() => {
    if (!currentUser) return;

    async function loadData() {
      setLoading(true);
      setError(null);

      try {
        const [jokesRes, countRes] = await Promise.all([
          fetch(`${API_BASE}/jokes`, { credentials: 'include' }),
          fetch(`${API_BASE}/jokes/count`),
        ]);

        const countBody = await countRes.json();
        setCount(countBody.data.count);

        if (jokesRes.ok) {
          const jokesBody = await jokesRes.json();
          setJokes(jokesBody.data.jokes);
        } else if (jokesRes.status === 403) {
          setJokes([]);
        } else {
          throw new Error(`Server returned ${jokesRes.status}`);
        }
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    }

    loadData();
  }, [currentUser]);

  function handleLogout() {
    fetch(`${API_BASE}/auth/logout`, {
      method: 'POST',
      credentials: 'include',
    }).then(() => {
      setCurrentUser(null);
      setJokes([]);
    });
  }

  if (authLoading) return <p>Loading...</p>;

  if (!currentUser) {
    return showRegister ? (
      <RegisterForm onSwitchToLogin={() => setShowRegister(false)} />
    ) : (
      <LoginForm
        onLogin={fetchCurrentUser}
        onSwitchToRegister={() => setShowRegister(true)}
      />
    );
  }

  return (
    <div>
      <h1>Ministry of Jokes</h1>

      <p>
        Welcome, {currentUser.username}!{' '}
        <button onClick={handleLogout}>Logout</button>
      </p>

      {currentUser.role === 'admin' && <AdminPanel />}

      <JokeCount count={count} />

      {currentUser.has_submitted ? (
        <>
          {loading && <p>Loading jokes...</p>}
          {error && <p style={{ color: 'red' }}>Error: {error}</p>}
          {!loading && !error && <JokeList jokes={jokes} />}
        </>
      ) : (
        <p>
          <em>
            Submit your first joke to unlock the archive. Leave a penny, take a penny.
          </em>
        </p>
      )}
    </div>
  );
}

export default App;
