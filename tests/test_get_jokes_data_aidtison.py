# Possible use for later
# from app.models import Joke
# from app.extensions import db


def test_get_jokes_returns_posted_joke(client):
    """
    GIVEN a MoJ application with a joke submitted via POST
    WHEN a GET request is made to /jokes
    THEN the response should contain the previously posted joke

    Level: HAPPY PATH
    """
    client.post('/jokes', json={'text': 'A test joke'})
    response = client.get('/jokes')
    assert response.status_code == 200
    data = response.get_json()
    texts = [j['text'] for j in data['data']['jokes']]
    assert 'A test joke' in texts


def test_get_jokes_returns_multiple(client):
    """
    GIVEN a MoJ application with multiple jokes posted
    WHEN a GET request is made to /jokes
    THEN all posted jokes should appear in the response

    Level: EDGE CASE
    """
    client.post('/jokes', json={'text': 'Joke one'})
    client.post('/jokes', json={'text': 'Joke two'})
    response = client.get('/jokes')
    data = response.get_json()
    assert len(data['data']['jokes']) == 2


def test_get_jokes_each_has_id_and_text(client):
    """
    GIVEN a MoJ application with a joke posted
    WHEN a GET request is made to /jokes
    THEN each joke in the list should have an id and text field

    Level: EDGE CASE
    """
    client.post('/jokes', json={'text': 'Check my shape'})
    response = client.get('/jokes')
    data = response.get_json()
    for joke in data['data']['jokes']:
        assert 'id' in joke
        assert 'text' in joke


def test_get_jokes_invalid_method(client):
    """
    GIVEN a running MoJ application
    WHEN a DELETE request is made to /jokes
    THEN the response should be 405 Method Not Allowed

    Level: ERROR CASE
    """
    response = client.delete('/jokes')
    assert response.status_code == 405
