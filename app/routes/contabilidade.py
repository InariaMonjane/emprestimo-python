from flask import Blueprint
from flask_login import login_required, current_user
from app.controllers.contabilidade_controller import ContabilidadeController

bp = Blueprint('contabilidade', __name__)

@bp.before_request
@login_required
def require_admin():
    if not current_user.is_admin():
        from flask import flash, redirect, url_for
        flash('Acesso negado. Apenas administradores.', 'error')
        return redirect(url_for('main.index'))

@bp.route('', methods=['GET'])
def index():
    return ContabilidadeController.index()
