from datasource.service.user_service_impl import UserServiceImpl
from datasource.repository.user_repository import UserRepository
from datasource.database import SessionLocal
from datasource.service.auth_service_impl import AuthServiceImpl
from domain.model.sign_up_request import SignUpRequest

repository = UserRepository(SessionLocal)
service = UserServiceImpl(repository)
auth_service = AuthServiceImpl(service)

request = SignUpRequest("bbbbbbbbb", "12345678")
request_fall = SignUpRequest("", "123456")
request_fall1 = SignUpRequest("   ", "123456")
request_fall2 = SignUpRequest("bebebe", "1")
request_login = SignUpRequest("veronika", "12345678")

def test_sign_up(request):
    try:
        return auth_service.sign_up(request)
    except Exception as e:
        return type(e).__name__


user1 = test_sign_up(request)
user2 = test_sign_up(request_fall)
user3 = test_sign_up(request_fall1)
user4 = test_sign_up(request_fall2)
user5 = test_sign_up(request_login)

print(user1, user2, user3, user4, user5)


