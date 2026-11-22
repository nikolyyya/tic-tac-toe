
from domain.exception.invalid_sign_up_request_error import InvalidSignUpRequest
import string


class SignUpRequest:
    MIN_LOGIN_LENGTH = 4
    MIN_PASSWORD_LENGTH = 7

    ALLOWED_LOGIN_CHARS = string.ascii_letters + string.digits + "_"

    def __init__(self, login, password):
        self.login = login
        self.password = password

    def validate(self):

        if not isinstance(self.login, str):
            raise InvalidSignUpRequest("Login must be a string")

        if not isinstance(self.password, str):
            raise InvalidSignUpRequest("Password must be a string")

        if not self.login or not self.password:
            raise InvalidSignUpRequest("Login and password are required")

        if self.login != self.login.strip():
            raise InvalidSignUpRequest("Login must not contain spaces at the beginning or end")

        if len(self.login) < self.MIN_LOGIN_LENGTH:
            raise InvalidSignUpRequest("Login is too short")

        if len(self.password) < self.MIN_PASSWORD_LENGTH:
            raise InvalidSignUpRequest("Password is too short")

        if not all(ch in self.ALLOWED_LOGIN_CHARS for ch in self.login):
            raise InvalidSignUpRequest("Login must contain only Latin letters, digits and underscores")

        if not all(ch.isascii() and ch.isprintable() for ch in self.password):
            raise InvalidSignUpRequest("Password must contain only printable ASCII characters")

        if ":" in self.login:
            raise InvalidSignUpRequest("Login cannot contain ':'")

        return True
