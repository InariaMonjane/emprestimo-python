from flask import redirect, url_for, flash, request
from flask_login import current_user
from app import db
from app.models.despesa import Despesa

class DespesaController:
    @staticmethod
    def index():
        from flask import render_template
        despesas = Despesa.query.order_by(Despesa.id.desc()).all()
        return render_template('despesas/index.html', despesas=despesas)
    
    @staticmethod
    def store():
        try:
            descricao = request.form.get('descricao')
            valor = float(request.form.get('valor'))
            
            if not descricao or not valor:
                flash('Por favor, preencha todos os campos.', 'error')
                return redirect(url_for('despesas.index'))
            
            despesa = Despesa(
                user_id=current_user.id,
                descricao=descricao,
                valor=valor
            )
            
            db.session.add(despesa)
            db.session.commit()
            
            flash('Despesa registada com sucesso!', 'success')
            return redirect(url_for('despesas.index'))
        except Exception as e:
            db.session.rollback()
            flash(f'Erro ao registrar despesa: {str(e)}', 'error')
            return redirect(url_for('despesas.index'))
