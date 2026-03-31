import pytest


class TestRatings:
    """Rating endpoint tests — organized by the three-level taxonomy from L7."""

    # --- HAPPY PATH ---

    def test_create_rating(self, client, auth_headers, sample_joke):
        """
        GIVEN an authenticated user and an existing joke
        WHEN they POST a valid rating to /jokes/<id>/ratings
        THEN the response should be 201 with the rating data

        Level: HAPPY PATH
        """
        response = client.post(
            f"/jokes/{sample_joke.id}/ratings",
            json={
                "funniness": 5,
                "appropriateness": 4,
                "originality": 3
            },
            headers=auth_headers
        )

        assert response.status_code == 201

        data = response.get_json()
        assert data["funniness"] == 5
        assert data["appropriateness"] == 4
        assert data["originality"] == 3


    # --- EDGE CASES ---

    def test_create_rating_boundary_values(self, client, auth_headers, sample_joke):
        """
        GIVEN valid boundary scores (1 and 5)
        WHEN the user submits a rating
        THEN the response should still be valid (201)

        Level: EDGE CASE
        """
        response = client.post(
            f"/jokes/{sample_joke.id}/ratings",
            json={
                "funniness": 1,
                "appropriateness": 5,
                "originality": 1
            },
            headers=auth_headers
        )

        assert response.status_code == 201


    # --- ERROR CASES ---

    def test_duplicate_rating_returns_409(self, client, auth_headers, sample_joke):
        """
        GIVEN a user has already rated a joke
        WHEN they POST another rating for the same joke
        THEN the response should be 409 conflict

        Level: ERROR CASE
        """
        payload = {
            "funniness": 5,
            "appropriateness": 4,
            "originality": 3
        }

        # First POST (should succeed)
        client.post(
            f"/jokes/{sample_joke.id}/ratings",
            json=payload,
            headers=auth_headers
        )

        # Second POST (should fail)
        response = client.post(
            f"/jokes/{sample_joke.id}/ratings",
            json=payload,
            headers=auth_headers
        )

        assert response.status_code == 409


    def test_invalid_score_returns_400(self, client, auth_headers, sample_joke):
        """
        GIVEN a score outside valid range
        WHEN the user submits the rating
        THEN the response should be 400 bad request

        Level: ERROR CASE
        """
        response = client.post(
            f"/jokes/{sample_joke.id}/ratings",
            json={
                "funniness": 6,  # invalid
                "appropriateness": 4,
                "originality": 3
            },
            headers=auth_headers
        )

        assert response.status_code == 400
