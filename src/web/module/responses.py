from flask import jsonify, make_response, request

def unauthorized_response():
    response = make_response(jsonify({"error": "Invalid credentials"}), 401)
    if request.headers.get("X-Requested-With") != "fetch":
        response.headers["WWW-Authenticate"] = 'Basic realm="Tic-Tac-Toe"'
    return response