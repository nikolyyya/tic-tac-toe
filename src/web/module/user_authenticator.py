from functools import wraps
from web.module.responses import unauthorized_response
from flask import g, request
from domain.exception.invalid_credentials_error import InvalidCredentialsError
from domain.service.auth_service import AuthService

class UserAuthenticator:
    def __init__(self, auth_service: AuthService):
        self.auth_service = auth_service

    def __call__(self, handler):
        @wraps(handler)
        def wrapper(*args, **kwargs):
            auth_header = request.headers.get("Authorization")
            if not auth_header:
                return unauthorized_response()

            try:
                g.user_id = self.auth_service.authorize(auth_header)
            except InvalidCredentialsError:
                return unauthorized_response()

            return handler(*args, **kwargs)

        return wrapper