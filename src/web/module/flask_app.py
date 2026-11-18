from flask import Flask, Blueprint

app = Flask(
    __name__,
    template_folder='../templates',
    static_folder='../static'    
)

auth_bp = Blueprint("auth", __name__)


