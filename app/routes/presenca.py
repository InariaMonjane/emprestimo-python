from flask import Blueprint
from flask_login import login_required
from app import db
from app.controllers.presenca_controller import PresencaController

bp = Blueprint('presenca', __name__)

@bp.route('/livroponto', methods=['GET'])
@login_required
def index():
    return PresencaController.index()

@bp.route('/livroponto/store', methods=['POST'])
@login_required
def store():
    return PresencaController.store()
