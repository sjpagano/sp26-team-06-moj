import { useState } from 'react';

const API_BASE = import.meta.env.VITE_API_BASE;

function RegisterForm({ onSwitchToLogin }) {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState(null);
  const [success, setSuccess] = useState(false);

  async function handleSubmit(e) {
    e.preventDefault();
    setError(null);

    const response = await fetch(`${API_BASE}/auth/register`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ username, password }),
    });

    const body = await response.json();

    if (response.ok) {
      setSuccess(true);
    } else {
      setError(body.error.message);
    }
  }

  if (success) {
    return (
      <div>
        <p>
          Account created!{' '}
          <button onClick={onSwitchToLogin}>Log in</button>
        </p>
      </div>
    );
  }

  return (
    <form onSubmit={handleSubmit}>
      <h2>Ministry Registration</h2>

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

      <button type="submit">Register</button>

      {error && <p style={{ color: 'red' }}>{error}</p>}

      <p>
        Already have an account?{' '}
        <button type="button" onClick={onSwitchToLogin}>
          Log in
        </button>
      </p>
    </form>
  );
}

export default RegisterForm;
