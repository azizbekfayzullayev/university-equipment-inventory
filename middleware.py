# middleware.py
from functools import wraps


def auth_middleware(func):
    """
    Public GitHub version:
    this middleware is intentionally a no-op so that
    all routes are accessible without session-based auth.
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        # In the private/org version we enforced an access_token
        # in the Flask session here. For the public version we
        # deliberately allow all calls through.
        return func(*args, **kwargs)

    return wrapper
