from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from app import db
from app.models.cliente import Cliente
from app.controllers.cliente_controller import ClienteController

bp = Blueprint('clientes', __name__)

@bp.route('')
@login_required
def index():
    clientes = Cliente.query.order_by(Cliente.id.desc()).all()
    return render_template('entidade/index.html', clientes=clientes)

@bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    if request.method == 'POST':
        return ClienteController.store()
    return render_template('balcao/entidade/create.html')

@bp.route('/dados', methods=['POST'])
@login_required
def get_data_client():
    return ClienteController.get_data_client()
