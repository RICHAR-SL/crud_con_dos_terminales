from flask import Blueprint, render_template
import flask_login
from . import model

bp = Blueprint("main", __name__)

@bp.route("/")
@flask_login.login_required
def index():
    messages = model.Message.query.all()
    return render_template("index.html", messages=messages)

@bp.route("/profile/<int:user_id>")
@flask_login.login_required
def profile(user_id):
    user = model.User.query.get_or_404(user_id)
    messages = model.Message.query.filter_by(user_id=user_id).all()
    return render_template("profile.html", user=user, messages=messages)

@bp.route("/message/<int:message_id>")
@flask_login.login_required
def message(message_id):
    message = model.Message.query.get_or_404(message_id)
    return render_template("message.html", message=message)