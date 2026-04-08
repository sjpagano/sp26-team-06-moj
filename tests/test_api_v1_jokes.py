class TestApiV1Jokes:
    """Tests for API v1 joke endpoints."""

    def test_api_v1_count_route_exists(self, client):
        """
        GIVEN an application with the API v1 blueprint registered
        WHEN the client sends GET /api/v1/jokes/count
        THEN the endpoint should resolve and not return 404

        Level: HAPPY PATH
        """
        response = client.get('/api/v1/jokes/count')
        assert response.status_code != 404

    def test_api_v1_count_route_returns_json(self, client):
        """
        GIVEN an application with the API v1 blueprint registered
        WHEN the client sends GET /api/v1/jokes/count
        THEN the response should be JSON with the standard
        envelope

        Level: HAPPY PATH
        """
        response = client.get('/api/v1/jokes/count')
        body = response.get_json()

        assert response.status_code == 200
        assert body["status"] == "ok"
        assert "data" in body
        assert "count" in body["data"]
