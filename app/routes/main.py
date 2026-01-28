from flask import Blueprint, render_template, jsonify
from flask_login import login_required
from app import db
from app.models.emprestimo import Emprestimo, Prestacao
from app.models.cliente import Cliente
from app.models.user import User
from app.models.despesa import Despesa

bp = Blueprint('main', __name__)

@bp.route('/')
@login_required
def index():
    contas = Emprestimo.query.count()
    entidades = Cliente.query.count()
    users = User.query.count()
    
    return render_template('home.html', 
                         contas=contas, 
                         entidades=entidades, 
                         users=users)

@bp.route('/home/grafico')
@login_required
def grafico():
    from datetime import datetime
    
    meses = ['Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho', 
             'Julho', 'Agosto', 'Setembro', 'Outubro', 'Novembro', 'Dezembro']
    
    emprestimos = []
    clientes = []
    despesas = []
    
    for i in range(1, 13):
        emprestimo = db.session.query(
            db.func.sum(Emprestimo.emprestimo)
        ).filter(
            db.func.extract('month', Emprestimo.created_at) == i
        ).scalar() or 0
        
        cliente = Cliente.query.filter(
            db.func.extract('month', Cliente.created_at) == i
        ).count()
        
        despesa = db.session.query(
            db.func.sum(Despesa.valor)
        ).filter(
            db.func.extract('month', Despesa.created_at) == i
        ).scalar() or 0
        
        emprestimos.append(float(emprestimo))
        clientes.append(cliente)
        despesas.append(float(despesa))
    
    return jsonify({
        'success': True,
        'meses': meses,
        'emprestimos': emprestimos,
        'clientes': clientes,
        'despesas': despesas
    })
