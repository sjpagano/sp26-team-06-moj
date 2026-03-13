from app.models import Joke
from app.extensions import db


def test_joke_repr_happy_path(app):
    """
    GIVEN a Joke object saved to the database with an assigned id
    WHEN __repr__ is called on the Joke
    THEN it should return a string in the format <Joke id>

    Level: HAPPY PATH
    """
    with app.app_context():
        joke = Joke(text='Why did the knight cross the road?')
        db.session.add(joke)
        db.session.commit()
        assert repr(joke) == f'<Joke {joke.id}>'


def test_joke_repr_returns_string(app):
    """
    GIVEN a Joke object saved to the database
    WHEN __repr__ is called
    THEN the return type should be a string

    Level: EDGE CASE
    """
    with app.app_context():
        joke = Joke(text='Another joke')
        db.session.add(joke)
        db.session.commit()
        assert isinstance(repr(joke), str)


def test_joke_repr_contains_id(app):
    """
    GIVEN a Joke object saved to the database
    WHEN __repr__ is called
    THEN the output should contain the joke's integer id

    Level: ERROR CASE
    """
    with app.app_context():
        joke = Joke(text='Test joke for id check')
        db.session.add(joke)
        db.session.commit()
        assert str(joke.id) in repr(joke)
