from flask import Blueprint
from flask_login import login_required, current_user
from app.controllers.colaborador_controller import ColaboradorController

bp = Blueprint('colaborador', __name__)

def require_admin():
    if not current_user.is_admin():
        from flask import flash, redirect, url_for
        flash('Acesso negado. Apenas administradores.', 'error')
        return redirect(url_for('main.index'))

@bp.route('/colaboradores', methods=['GET'])
@login_required
def index():
    require_admin()
    return ColaboradorController.index()

@bp.route('/colaborador/store', methods=['POST'])
@login_required
def store():
    require_admin()
    return ColaboradorController.store()

@bp.route('/colaborador/password/formChange', methods=['GET'])
@login_required
def show_change_password():
    return ColaboradorController.show_change_password()

@bp.route('/colaborador/password/change', methods=['POST'])
@login_required
def change_password():
    return ColaboradorController.change_password()
