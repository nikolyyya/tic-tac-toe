from flask import jsonify, make_response

def unauthorized_response():
    response = make_response(jsonify({"error": "Invalid data"}), 401)
    response.headers["WWW-Authenticate"] = 'Basic realm="Tic-Tac-Toe"'
    return response