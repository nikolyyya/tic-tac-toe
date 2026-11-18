from datasource.repository.constructor_repository import GameRepository
from datasource.service.game_service_impl import GameServiceImpl
from datasource.database import SessionLocal as session_factory
from datasource.repository.user_repository import UserRepository
from datasource.service.user_service_impl import UserServiceImpl
from datasource.service.auth_service_impl import AuthServiceImpl
from web.module.user_authenticator import UserAuthenticator

class Container:
    def __init__(self):
        self.game_repository = GameRepository(session_factory)
        self.game_service = GameServiceImpl(self.game_repository)
        self.user_repository = UserRepository(session_factory)
        self.user_service = UserServiceImpl(self.user_repository)
        self.auth_service = AuthServiceImpl(self.user_service)
        self.user_auth = UserAuthenticator(self.auth_service)
        
container = Container()