import uuid
from abc import ABC, abstractmethod

class AuthService(ABC):
    @abstractmethod
    def sign_up(self, request) -> bool:
        pass

    @abstractmethod
    def authorize(self, header) -> uuid.UUID:
        pass