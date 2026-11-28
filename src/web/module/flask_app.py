import os
import secrets

from dotenv import load_dotenv
from flask import Flask, Blueprint

load_dotenv()

app = Flask(
    __name__,
    template_folder='../templates',
    static_folder='../static',
)
app.config.update(
    SECRET_KEY=os.getenv("FLASK_SECRET_KEY") or secrets.token_hex(32),
    SESSION_COOKIE_SAMESITE="Lax",
)

auth_bp = Blueprint("auth", __name__)
