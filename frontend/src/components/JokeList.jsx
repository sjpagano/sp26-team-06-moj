// JokeList.jsx — Renders an array of jokes as a list

function JokeList({ jokes }) {
  return (
    <ul>
      {jokes.map(joke => (
        <li key={joke.id}>
          <strong>{joke.text}</strong> — {joke.author}
        </li>
      ))}
    </ul>
  );
}

export default JokeList;