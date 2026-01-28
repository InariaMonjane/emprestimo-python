from flask import redirect, url_for, flash, request, render_template
from app import db
from app.models.contabilidade import Filiacao

class FiliacaoController:
    @staticmethod
    def index():
        filiacoes = Filiacao.query.all()
        return render_template('filiacao/index.html', filiacoes=filiacoes)
    
    @staticmethod
    def store():
        try:
            localizacao = request.form.get('localizacao')
            
            if not localizacao:
                flash('Por favor, informe a localização.', 'error')
                return redirect(url_for('filiacao.index'))
            
            # Verificar se já existe
            filiacao_existente = Filiacao.query.filter_by(localizacao=localizacao).first()
            if filiacao_existente:
                flash(f'Já temos uma filiação em {localizacao}', 'error')
                return redirect(url_for('filiacao.index'))
            
            nova_filiacao = Filiacao(
                localizacao=localizacao,
                saldo=0.00
            )
            
            db.session.add(nova_filiacao)
            db.session.commit()
            
            flash(f'{localizacao} registado com sucesso!', 'success')
            return redirect(url_for('filiacao.index'))
        except Exception as e:
            db.session.rollback()
            flash(f'Erro ao registrar filiação: {str(e)}', 'error')
            return redirect(url_for('filiacao.index'))
