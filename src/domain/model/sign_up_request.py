from domain.exception.invalid_sign_up_request_error import InvalidSignUpRequest


class SignUpRequest:
    MIN_LOGIN_LENGTH = 4
    MIN_PASSWORD_LENGTH = 7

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

        if ":" in self.login:
            raise InvalidSignUpRequest("Login cannot contain ':'")

        return True