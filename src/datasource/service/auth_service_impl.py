import uuid
import base64
import binascii

from domain.service.auth_service import AuthService
from domain.exception.invalid_credentials_error import InvalidCredentialsError
from domain.service.user_service import UserService
from domain.exception.user_not_found_error import UserNotFoundError
from domain.model.sign_up_request import SignUpRequest
from domain.exception.user_already_exists import UserAlreadyExists

class AuthServiceImpl(AuthService):
    def __init__(self, user_service: UserService):
        self.user_service = user_service

    def sign_up(self, request: SignUpRequest) -> bool:
        request.validate()

        try:
            self.user_service.create_user(request.login, request.password)
        except UserAlreadyExists:
            return False

        return True


    @staticmethod
    def valid_header(header):
        if not isinstance(header, str):
            raise InvalidCredentialsError()

        schema, sep, encoded = header.partition(" ")

        if not sep or schema.lower() != "basic" or not encoded:
            raise InvalidCredentialsError()

        try:
            decoded_bytes = base64.b64decode(encoded, validate=True)
            decoded = decoded_bytes.decode("utf-8")
        except (ValueError, UnicodeDecodeError, binascii.Error):
            raise InvalidCredentialsError()

        try:
            login, password = decoded.split(":", 1)
        except ValueError:
            raise InvalidCredentialsError()

        if not login or not password:
            raise InvalidCredentialsError()

        return login, password
    
    def authorize(self, header) -> uuid.UUID:
        login, password = self.valid_header(header)

        try:
            user = self.user_service.get_by_login(login)
        except UserNotFoundError:
            raise InvalidCredentialsError()

        if user.check_password(password):
            return user.id

        raise InvalidCredentialsError()