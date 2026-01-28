from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from datetime import date
from app import db
from app.models.emprestimo import Emprestimo, Prestacao
from app.models.cliente import Cliente
from app.controllers.emprestimo_controller import EmprestimoController

bp = Blueprint('emprestimos', __name__)

@bp.route('/contas')
@login_required
def index():
    from datetime import datetime
    hoje = datetime.now().date()
    contas = Emprestimo.query.filter(
        db.func.date(Emprestimo.created_at) == hoje
    ).all()
    return render_template('emprestimo/contas.html', contas=contas)

@bp.route('/prestacao/mora')
@login_required
def mora():
    mora = Prestacao.query.filter(
        Prestacao.estado == 'Pendente',
        Prestacao.dataPrevista < date.today()
    ).all()
    return render_template('emprestimo/mora.html', mora=mora)

@bp.route('/prestacao/pagar')
@login_required
def pagar():
    pagar = Prestacao.query.filter(
        Prestacao.estado == 'Pendente',
        Prestacao.dataPrevista == date.today()
    ).all()
    return render_template('emprestimo/pagar.html', pagar=pagar)

@bp.route('/create', methods=['GET'])
@bp.route('/create/<int:client_id>', methods=['GET'])
@login_required
def create(client_id=None):
    cliente = None
    if client_id:
        cliente = Cliente.query.get_or_404(client_id)
    return render_template('emprestimo/create.html', cliente=cliente)

@bp.route('/store', methods=['POST'])
@login_required
def store():
    return EmprestimoController.store()

@bp.route('/dados', methods=['POST'])
@login_required
def get_data_emprestimo():
    return EmprestimoController.get_data_emprestimo()

@bp.route('/remove/<int:emprestimo_id>', methods=['GET'])
@login_required
def destroy(emprestimo_id):
    return EmprestimoController.destroy(emprestimo_id)
