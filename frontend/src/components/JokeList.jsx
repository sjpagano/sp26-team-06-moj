// JokeList.jsx — Renders an array of jokes as a list

function JokeList({ jokes }) {
  return (
    <ul>
      {jokes.map(joke => (
        <li key={joke.id}>
          <strong>{joke.text}</strong> — {joke.author}

          <span className="ai-rating">
            {joke.ai_rating !== null ? ` ⭐ ${joke.ai_rating}/10` : ' —'}
          </span>
        </li>
      ))}
    </ul>
  );
}

export default JokeList;