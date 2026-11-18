from abc import ABC, abstractmethod

class UserService(ABC):

    @abstractmethod
    def create_user(self, domain_user):
        pass

    @abstractmethod
    def get_by_login(self, login):
        pass

    @abstractmethod
    def get_by_id(self, user_id):
        pass