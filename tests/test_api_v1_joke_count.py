class TestJokeCountEndpoint:
    """Tests for GET /api/v1/jokes/count"""

    def test_joke_count_returns_200(self, client):
        """GIVEN an application with the API v1 blueprint
        WHEN the client sends GET /api/v1/jokes/count
        THEN the response status code should be 200
        Level: HAPPY PATH
        """
        response = client.get('/api/v1/jokes/count')
        assert response.status_code == 200

    def test_joke_count_returns_envelope(self, client):
        """GIVEN an application with jokes in the database
        WHEN the client sends GET /api/v1/jokes/count
        THEN the response body should contain 'data.count' and 'status' == 'ok'
        Level: HAPPY PATH
        """
        response = client.get('/api/v1/jokes/count')
        body = response.get_json()
        assert body["status"] == "ok"
        assert isinstance(body["data"]["count"], int)

    def test_joke_count_zero_when_empty(self, client):
        """GIVEN no jokes exist in the database
        WHEN the client sends GET /api/v1/jokes/count
        THEN the response body 'data.count' should be 0
        Level: EDGE CASE
        """
        # test logic here

    def test_joke_count_wrong_method_returns_405(self, client):
        """GIVEN an application
        WHEN the client sends POST /api/v1/jokes/count
        THEN the response status code should be 405
        Level: ERROR CASE
        """
        response = client.post('/api/v1/jokes/count')
        assert response.status_code == 405

    def test_joke_count_increments_after_insert(self, client, sample_joke):
        """GIVEN an application with jokes in the database
        WHEN a new joke is inserted via the test client
        THEN GET /api/v1/jokes/count should return a count incremented by 1
        Level: HAPPY PATH
        """
        # Get initial count
        response = client.get('/api/v1/jokes/count')
        initial_count = response.get_json()["data"]["count"]

        # Insert a joke
        client.post('/api/v1/jokes', json={"text": "Why did the chicken cross the road? To test!"})

        # Get new count
        response = client.get('/api/v1/jokes/count')
        new_count = response.get_json()["data"]["count"]

        assert new_count == initial_count + 1
