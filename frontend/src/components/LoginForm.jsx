import { useState } from 'react';

const API_BASE = import.meta.env.VITE_API_BASE;

function LoginForm({ onLogin, onSwitchToRegister }) {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState(null);

  async function handleSubmit(e) {
    e.preventDefault();
    setError(null);

    const response = await fetch(`${API_BASE}/auth/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      credentials: 'include',
      body: JSON.stringify({ username, password }),
    });

    const body = await response.json();

    if (response.ok) {
      onLogin();
    } else {
      setError(body.error.message);
    }
  }

  return (
    <form onSubmit={handleSubmit}>
      <h2>Ministry Login</h2>

      <input
        value={username}
        onChange={(e) => setUsername(e.target.value)}
        placeholder="Username"
        required
      />

      <input
        value={password}
        onChange={(e) => setPassword(e.target.value)}
        type="password"
        placeholder="Password"
        required
      />

      <button type="submit">Log In</button>

      {error && <p style={{ color: 'red' }}>{error}</p>}

      <p>
        No account?{' '}
        <button type="button" onClick={onSwitchToRegister}>
          Register
        </button>
      </p>
    </form>
  );
}

export default LoginForm;
