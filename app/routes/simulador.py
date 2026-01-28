from flask import Blueprint, render_template, request, jsonify
from flask_login import login_required
from app.controllers.simulador_controller import SimuladorController

bp = Blueprint('simulador', __name__)

@bp.route('')
@login_required
def index():
    return render_template('balcao/simulador/simulador.html')

@bp.route('/start', methods=['POST'])
@login_required
def start():
    return SimuladorController.start()
