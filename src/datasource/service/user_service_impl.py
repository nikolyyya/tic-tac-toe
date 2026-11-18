from datasource.repository.user_repository import UserRepository
from domain.exception.user_not_found_error import UserNotFoundError
from domain.service.user_service import UserService
from domain.model.user import User

class UserServiceImpl(UserService):
    def __init__(self, repository: UserRepository):
        self.repository = repository

    def create_user(self, login, password):
        user = User.new(login, password)
        self.repository.save(user)
        return user


    def get_by_login(self, login):
        user = self.repository.get_by_login(login)
        if user is None:
            raise UserNotFoundError()
        return user
    

    def get_by_id(self, user_id):
        user = self.repository.get_by_id(user_id)
        if user is None:
            raise UserNotFoundError()
        return user
        
