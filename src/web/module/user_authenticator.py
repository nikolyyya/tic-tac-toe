from functools import wraps
from uuid import UUID

from flask import g, render_template, request, session

from domain.exception.invalid_credentials_error import InvalidCredentialsError
from domain.service.auth_service import AuthService
from web.module.responses import unauthorized_response


class UserAuthenticator:
    def __init__(self, auth_service: AuthService):
        self.auth_service = auth_service

    def __call__(self, handler):
        return self._protect(handler)

    def page(self, handler):
        return self._protect(handler, allow_session=True)

    def _protect(self, handler, allow_session=False):
        @wraps(handler)
        def wrapper(*args, **kwargs):
            auth_header = request.headers.get("Authorization")

            if allow_session and not auth_header:
                user_id = session.get("user_id")
                if user_id is None:
                    return render_template("login.html", return_to=request.path), 401
                g.user_id = UUID(user_id)
            else:
                try:
                    g.user_id = self.auth_service.authorize(auth_header)
                except InvalidCredentialsError:
                    return unauthorized_response()

            return handler(*args, **kwargs)

        return wrapper
