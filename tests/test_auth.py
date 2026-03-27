from app.models import User


# ----------------------------
# HAPPY PATH
# ----------------------------
def test_register_new_user(client, app):
    """
    GIVEN a valid username and password
    WHEN a POST request is made to /register
    THEN a new user is created with default role 'joke-teller'
    Level: HAPPY PATH
    """
    response = client.post('/register', json={
        'username': 'newuser',
        'password': 'password123'
    })

    assert response.status_code == 201
    data = response.get_json()
    assert data['username'] == 'newuser'

    # Verify user exists in DB with correct role
    with app.app_context():
        user = User.query.filter_by(username='newuser').first()
        assert user is not None
        assert user.role == 'joke-teller'


# ----------------------------
# EDGE CASE
# ----------------------------
def test_register_duplicate_username(client):
    """
    GIVEN a username that already exists
    WHEN a POST request is made to /register with the same username
    THEN the response should be 409 Conflict
    Level: EDGE CASE
    """
    client.post('/register', json={
        'username': 'duplicate',
        'password': 'password123'
    })

    response = client.post('/register', json={
        'username': 'duplicate',
        'password': 'newpassword'
    })

    assert response.status_code == 409
    data = response.get_json()
    assert 'error' in data


# ----------------------------
# EDGE CASE (LOGIN VALIDATION)
# ----------------------------
def test_login_missing_fields(client):
    """
    GIVEN a login request missing required fields
    WHEN POST /login is called
    THEN the response returns 400

    Level: EDGE CASE
    """
    response = client.post('/login', json={"password": "test"})
    assert response.status_code == 400


# ----------------------------
# ERROR CASE (NON-ADMIN USER)
# ----------------------------
def test_admin_route_as_joke_teller_forbidden(authenticated_client):
    """
    GIVEN a logged-in user with role 'joke-teller'
    WHEN a GET request is made to /admin/users
    THEN the response should be 403 Forbidden
    Level: ERROR CASE
    """
    response = authenticated_client.get('/admin/users')

    assert response.status_code == 403
    data = response.get_json()
    assert data['error'] == 'Forbidden'


# ----------------------------
# ERROR CASE (UNAUTHENTICATED USER)
# ----------------------------
def test_admin_route_without_login_unauthorized(client):
    """
    GIVEN a user who is not logged in
    WHEN a GET request is made to /admin/users
    THEN the response should be 401 Unauthorized
    Level: ERROR CASE
    """
    response = client.get('/admin/users')

    # THIS TEST SHOULD FAIL UNTIL YOU FIX THE PLANTED BUG
    assert response.status_code == 401
