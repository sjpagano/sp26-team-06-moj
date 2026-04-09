import { useState } from 'react';
import JokeList from './components/JokeList';
import JokeCount from './components/JokeCount';

// Hardcoded joke data — stands in for the Flask API until ICEX 11
const JOKES = [
  { id: 1, text: "Why did the chicken cross the road?", author: "alice" },
  { id: 2, text: "A priest and a rabbi walk into a bar...", author: "bob" },
  { id: 3, text: "Why do programmers prefer dark mode?", author: "carol" },
];

function App() {
  // useState(true) — jokes are visible by default
  // setShowJokes toggles visibility when the button is clicked
  const [showJokes, setShowJokes] = useState(true);

  return (
    <div>
      <h1>Ministry of Jokes</h1>

      {/* Count is derived from the array length — not a separate variable */}
      <JokeCount count={JOKES.length} />

      {/* Button toggles showJokes between true and false */}
      <button onClick={() => setShowJokes(!showJokes)}>
        {showJokes ? "Hide Jokes" : "Show Jokes"}
      </button>

      {/* Conditional rendering: show JokeList only when showJokes is true */}
      {showJokes && <JokeList jokes={JOKES} />}
    </div>
  );
}

export default App;