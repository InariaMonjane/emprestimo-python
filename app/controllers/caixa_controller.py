from flask import redirect, url_for, flash, request
from datetime import date
from app import db
from app.models.emprestimo import Prestacao
from app.models.contabilidade import Contabilidade, Filiacao
from flask_login import current_user

class CaixaController:
    @staticmethod
    def pay():
        try:
            prestacao_id = request.form.get('prestacao_id')
            multa = float(request.form.get('multa', 0))
            
            prestacao = Prestacao.query.get_or_404(prestacao_id)
            prestacao.user_id = current_user.id
            prestacao.dataPagamento = date.today()
            prestacao.vMulta = multa
            prestacao.estado = 'Pago'
            
            db.session.add(prestacao)
            
            # Registrar contabilidade
            if current_user.colaborador and current_user.colaborador.filiacao:
                filiacao = current_user.colaborador.filiacao
                valor_pagamento = float(prestacao.opcao1) + multa
                novo_saldo = float(filiacao.saldo) + valor_pagamento
                
                contabilidade = Contabilidade(
                    prestacao_id=prestacao.id,
                    descricao=f'Pagamento da {prestacao.numero}ª prestação',
                    debito=valor_pagamento,
                    saldo=novo_saldo
                )
                db.session.add(contabilidade)
                
                filiacao.saldo = novo_saldo
                db.session.add(filiacao)
            
            db.session.commit()
            
            flash(f'Pagamento da {prestacao.numero}ª prestação realizado com sucesso!', 'success')
            return redirect(url_for('caixa.show'))
        except Exception as e:
            db.session.rollback()
            flash(f'Erro ao processar pagamento: {str(e)}', 'error')
            return redirect(url_for('caixa.show'))
