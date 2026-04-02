import logging


class TestLogging:
    """Verify that MoJ route handlers emit structured log events."""

    def test_login_emits_log_event(self, client, caplog):
        """
        GIVEN a registered user
        WHEN they POST valid credentials to /login
        THEN an INFO log entry with event 'login_success' should be emitted

        Level: HAPPY PATH
        """
        client.post("/register", data={
            "username": "testuser",
            "password": "testpass"
        })

        with caplog.at_level(logging.INFO):
            response = client.post("/login", data={
                "username": "testuser",
                "password": "testpass"
            })

        assert response.status_code in (200, 302)
        assert any(
            record.levelname == "INFO" and
            hasattr(record, "event") and
            record.event == "login_success" and
            hasattr(record, "user_id")
            for record in caplog.records
        )

    def test_login_failure_emits_warning(self, client, caplog):
        """
        GIVEN invalid login credentials
        WHEN the user POSTs to /login
        THEN a WARNING log entry with event 'login_failure' should be emitted

        Level: ERROR CASE
        """
        with caplog.at_level(logging.WARNING):
            response = client.post("/login", data={
                "username": "wronguser",
                "password": "wrongpass"
            })

        assert response.status_code in (200, 401, 302)
        assert any(
            record.levelname == "WARNING" and
            hasattr(record, "event") and
            record.event == "login_failure"
            for record in caplog.records
        )

    def test_rating_created_emits_log_event(self, client, caplog):
        """
        GIVEN a logged-in user and an existing joke
        WHEN they POST a rating to /jokes/<id>/ratings
        THEN an INFO log entry with event 'rating_created' and joke_id should be emitted

        Level: HAPPY PATH
        """
        client.post("/register", data={
            "username": "rater",
            "password": "testpass"
        })
        client.post("/login", data={
            "username": "rater",
            "password": "testpass"
        })

        client.post("/jokes", data={
            "content": "Why did the chicken cross the road?"
        })

        joke_id = 1

        with caplog.at_level(logging.INFO):
            response = client.post(f"/jokes/{joke_id}/ratings", data={
                "funniness": 5,
                "appropriateness": 4,
                "originality": 3
            })

        assert response.status_code in (200, 201, 302)
        assert any(
            record.levelname == "INFO" and
            hasattr(record, "event") and
            record.event == "rating_created" and
            hasattr(record, "joke_id")
            for record in caplog.records
        )