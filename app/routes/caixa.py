from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app import db
from app.models.emprestimo import Emprestimo, Prestacao
from app.controllers.caixa_controller import CaixaController

bp = Blueprint('caixa', __name__)

@bp.route('/show')
@login_required
def show():
    emprestimo_id = request.args.get('emprestimo_id')
    emprestimo = None
    prestacoes = []
    
    if emprestimo_id:
        emprestimo = Emprestimo.query.get(emprestimo_id)
        if emprestimo:
            prestacoes = emprestimo.prestacoes_rel
    
    return render_template('emprestimo/conta.html', 
                         emprestimo=emprestimo, 
                         prestacoes=prestacoes)

@bp.route('/prestacao/pay', methods=['POST'])
@login_required
def pay():
    return CaixaController.pay()

@bp.route('/consulta')
@login_required
def consulta():
    # Apenas para administradores
    if not current_user.is_admin():
        flash('Acesso negado.', 'error')
        return redirect(url_for('main.index'))
    
    contas = Prestacao.query.filter_by(estado='Pago').all()
    return render_template('caixa/consulta.html', contas=contas)
