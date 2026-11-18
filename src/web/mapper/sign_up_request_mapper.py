from domain.model.sign_up_request import SignUpRequest as DomainSignUpRequest

def sign_up_web_to_domain(web_sign_up_request):
    domain_sign_up_request = DomainSignUpRequest(web_sign_up_request.login, web_sign_up_request.password)
    return domain_sign_up_request
