from web.module.flask_app import auth_bp
from di.container import container
from web.model.sign_up_request import SignUpRequest as WebSignUpRequest
from flask import jsonify, request, session
from web.mapper.sign_up_request_mapper import sign_up_web_to_domain
from domain.exception.invalid_sign_up_request_error import InvalidSignUpRequest
from domain.exception.invalid_credentials_error import InvalidCredentialsError
from web.module.responses import unauthorized_response
from web.mapper.auth_mapper import uuid_domain_to_web

auth_service = container.auth_service
user_auth = container.user_auth

@auth_bp.route('/signup', methods=['POST'])
def auth_sign_up():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({'error': 'Incorrect data'}), 400
    login, password = data.get("login"), data.get("password")
    web_sign_up_request = WebSignUpRequest(login, password)
    domain_sign_up_request = sign_up_web_to_domain(web_sign_up_request)
    try:
        sign_up_user = auth_service.sign_up(domain_sign_up_request)
    except InvalidSignUpRequest as error:
        return jsonify({'error': str(error)}), 400

    if not sign_up_user:
        return jsonify({'error': "Login is already taken"}), 409

    return jsonify({"success": True}), 201

@auth_bp.route('/login', methods=['POST'])
def auth_login():
    header = request.headers.get("Authorization")
    if header is None:
        return unauthorized_response()
    try:
        user_id = auth_service.authorize(header)
    except InvalidCredentialsError:
        return unauthorized_response()

    session.clear()
    session["user_id"] = str(user_id)
    return jsonify(uuid_domain_to_web(user_id)), 200


@auth_bp.route('/logout', methods=['POST'])
@user_auth
def auth_logout():
    session.clear()
    return '', 204
