# test_api_v1_jokes.py
# Tests for GET /api/v1/jokes


def test_api_v1_count_route_exists(client):
    """
    GIVEN an application with the API v1 blueprint registered
    WHEN the client sends GET /api/v1/jokes/count
    THEN the endpoint should resolve and not return 404

    Level: HAPPY PATH
    """
    response = client.get('/api/v1/jokes/count')
    assert response.status_code != 404


def test_api_v1_count_route_returns_json(client):
    """
    GIVEN an application with the API v1 blueprint registered
    WHEN the client sends GET /api/v1/jokes/count
    THEN the response should be JSON with the standard envelope

    Level: HAPPY PATH
    """
    response = client.get('/api/v1/jokes/count')
    body = response.get_json()

    assert response.status_code == 200
    assert body["status"] == "ok"
    assert "data" in body
    assert "count" in body["data"]


def test_get_jokes_requires_auth(client):
    """
    GIVEN an unauthenticated client
    WHEN GET /api/v1/jokes
    THEN 401 UNAUTHORIZED

    Level: ERROR CASE
    """
    response = client.get('/api/v1/jokes')
    assert response.status_code == 401


def test_get_jokes_returns_200(authenticated_client):
    """
    GIVEN an authenticated user who has submitted a joke
    WHEN GET /api/v1/jokes
    THEN 200 OK

    Level: HAPPY PATH
    """
    response = authenticated_client.get('/api/v1/jokes')
    assert response.status_code == 200


def test_get_jokes_returns_envelope(authenticated_client):
    """
    GIVEN an authenticated user with jokes
    WHEN GET /api/v1/jokes
    THEN response contains data.jokes and status ok

    Level: HAPPY PATH
    """
    response = authenticated_client.get('/api/v1/jokes')
    body = response.get_json()

    assert body["status"] == "ok"
    assert isinstance(body["data"]["jokes"], list)


def test_get_jokes_fields_are_filtered(authenticated_client, sample_joke):
    response = authenticated_client.get('/api/v1/jokes')
    body = response.get_json()

    assert isinstance(body["data"]["jokes"], list)
    for joke in body["data"]["jokes"]:
        assert set(joke.keys()) == {"ai_rating", "id", "text", "author"}


def test_get_jokes_wrong_method_returns_405(authenticated_client):
    """
    GIVEN an authenticated client
    WHEN DELETE /api/v1/jokes
    THEN 405

    Level: ERROR CASE
    """
    response = authenticated_client.delete('/api/v1/jokes')
    assert response.status_code == 405


def test_get_jokes_without_submission_returns_403(client, seed_user):
    """
    GIVEN logged-in user with NO jokes
    WHEN GET /api/v1/jokes
    THEN 403 HAS_NOT_SUBMITTED

    Level: EDGE CASE
    """
    client.post(
        '/api/v1/auth/login',
        json={'username': 'alice', 'password': 'correctpassword'}
    )

    response = client.get('/api/v1/jokes')

    assert response.status_code == 403
    assert response.get_json()['error']['code'] == 'HAS_NOT_SUBMITTED'
