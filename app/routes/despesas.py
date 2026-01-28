from flask import Blueprint
from flask_login import login_required, current_user
from app.controllers.despesa_controller import DespesaController

bp = Blueprint('despesas', __name__)

@bp.before_request
@login_required
def require_admin():
    if not current_user.is_admin():
        from flask import flash, redirect, url_for
        flash('Acesso negado. Apenas administradores.', 'error')
        return redirect(url_for('main.index'))

@bp.route('', methods=['GET'])
def index():
    return DespesaController.index()

@bp.route('/store', methods=['POST'])
def store():
    return DespesaController.store()
