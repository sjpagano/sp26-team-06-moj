import pytest

from app.models import User

def test_repr_happy_path():
    """
    Level: HAPPY PATH
    GIVEN a User instance with a normal username
    WHEN repr(user) is called
    THEN it returns the expected string in the form '<User {username}>'
    """
    user = User(username="alice", password_hash="irrelevanthash")
    result = repr(user)
    assert result == "<User alice>"


def test_repr_edge_case_unicode_and_whitespace():
    """
    Level: EDGE CASE
    GIVEN a User instance whose username contains unicode characters and whitespace
    WHEN repr(user) is called
    THEN the returned string includes the exact username (unicode and spaces preserved)
    """
    username = " Johnäthon 🗿 "
    user = User(username=username, password_hash="irrelevanthash")
    result = repr(user)
    assert result == f"<User {username}>"


def test_repr_error_case_missing_username_attribute():
    """
    Level: ERROR CASE
    GIVEN a User instance that has had its username attribute removed
    WHEN repr(user) is called
    THEN either an AttributeError is raised OR repr returns '<User None>', both indicate a malformed instance
    """
    user = User(username="bob", password_hash="irrelevanthash")
    if hasattr(user, "__dict__"):
        user.__dict__.pop("username", None)
    else:
        user.username = None
    try:
        result = repr(user)
    except AttributeError:
        return
    else:
        assert result == "<User None>", "When username is missing, repr should be '<User None>' or raise AttributeError"