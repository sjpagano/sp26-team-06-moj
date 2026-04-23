from unittest.mock import MagicMock, patch

import pytest
import requests

from app.routes.api_v1.jokes import parse_rating


def test_rate_joke_stores_ai_rating(authenticated_client, sample_joke):
    """
    GIVEN an authenticated user and an existing joke
    WHEN they POST to /api/v1/jokes/<id>/rate and Ollama returns a valid rating
    THEN the response should be 200 with the parsed ai_rating stored in the joke

    Level: HAPPY PATH
    """
    mock_response = MagicMock()
    mock_response.json.return_value = {"response": "7"}
    mock_response.raise_for_status.return_value = None

    with patch("requests.post", return_value=mock_response):
        resp = authenticated_client.post(f"/api/v1/jokes/{sample_joke.id}/rate")

    assert resp.status_code == 200
    payload = resp.get_json()
    assert payload["status"] == "ok"
    assert payload["data"]["joke_id"] == sample_joke.id
    assert payload["data"]["ai_rating"] == 7


def test_rate_joke_handles_ollama_unavailable(authenticated_client, sample_joke):
    """
    GIVEN an authenticated user and an existing joke
    WHEN Ollama cannot be reached during POST /api/v1/jokes/<id>/rate
    THEN the response should be 503 with OLLAMA_UNAVAILABLE

    Level: ERROR CASE
    """
    with patch("requests.post", side_effect=requests.exceptions.ConnectionError()):
        resp = authenticated_client.post(f"/api/v1/jokes/{sample_joke.id}/rate")

    assert resp.status_code == 503
    payload = resp.get_json()
    assert payload["error"]["code"] == "OLLAMA_UNAVAILABLE"


def test_rate_joke_requires_authentication(client, sample_joke):
    """
    GIVEN an unauthenticated client
    WHEN they POST to /api/v1/jokes/<id>/rate
    THEN the response should be 401 UNAUTHORIZED

    Level: ERROR CASE
    """
    resp = client.post(f"/api/v1/jokes/{sample_joke.id}/rate")
    assert resp.status_code == 401


def test_parse_rating_with_prose_response():
    """
    GIVEN the string "I'd give it a 7 out of 10"
    WHEN parse_rating() is called
    THEN it returns the integer 7

    Level: EDGE CASE
    """
    assert parse_rating("I'd give it a 7 out of 10") == 7


def test_parse_rating_with_no_number():
    """
    GIVEN the string "This joke is inappropriate."
    WHEN parse_rating() is called
    THEN it returns None

    Level: ERROR CASE
    """
    assert parse_rating("This joke is inappropriate.") is None