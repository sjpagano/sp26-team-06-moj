from app import create_app


def test_create_app_happy_path():
    """
    Level: HAPPY PATH
    GIVEN the application factory create_app()
    WHEN the function is called
    THEN a Flask application instance is returned
    """
    app = create_app()

    assert app is not None
    assert app.name is not None


def test_create_app_edge_case():
    """
    Level: EDGE CASE
    GIVEN the application factory create_app()
    WHEN the function is called multiple times
    THEN each call returns a new Flask app instance
    """
    app1 = create_app()
    app2 = create_app()

    assert app1 is not app2


def test_create_app_error_case():
    """
    Level: ERROR CASE
    GIVEN the application factory create_app()
    WHEN checking required config keys
    THEN the confign should have expected default settings
    """
    app = create_app()

    assert "TESTING" in app.config