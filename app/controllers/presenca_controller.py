from flask import redirect, url_for, flash, request, render_template
from flask_login import current_user
from datetime import date, datetime
from app import db
from app.models.presenca import Presenca

class PresencaController:
    @staticmethod
    def index():
        presencas = Presenca.query.filter_by(
            user_id=current_user.id
        ).order_by(Presenca.id.desc()).all()
        
        # Verificar se já existe presença hoje
        hoje = date.today()
        presenca_hoje = Presenca.query.filter(
            Presenca.user_id == current_user.id,
            db.func.date(Presenca.created_at) == hoje
        ).order_by(Presenca.id.desc()).first()
        
        # Se a última presença de hoje foi "Saída", não há presença ativa
        presenca = None
        if presenca_hoje and presenca_hoje.estado == 'Entrada':
            presenca = presenca_hoje
        
        return render_template('livroponto.html', presenca=presenca, presencas=presencas)
    
    @staticmethod
    def store():
        try:
            estado = request.form.get('estado')
            observacao = request.form.get('observacao') or None
            
            if estado not in ['Entrada', 'Saída']:
                flash('Estado inválido.', 'error')
                return redirect(url_for('presenca.index'))
            
            presenca = Presenca(
                user_id=current_user.id,
                estado=estado,
                observacao=observacao
            )
            
            db.session.add(presenca)
            db.session.commit()
            
            mensagem = 'Saída marcada!' if estado == 'Saída' else 'Presença marcada!'
            flash(mensagem, 'success')
            return redirect(url_for('presenca.index'))
        except Exception as e:
            db.session.rollback()
            flash(f'Erro ao registrar presença: {str(e)}', 'error')
            return redirect(url_for('presenca.index'))
