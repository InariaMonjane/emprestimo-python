from flask import redirect, url_for, flash, request, jsonify
from datetime import datetime, date, timedelta
from calendar import monthrange
from app import db
from app.models.emprestimo import Emprestimo, Prestacao, Garantia
from app.models.contabilidade import Contabilidade, Filiacao
from app.models.cliente import Cliente
from flask_login import current_user

class EmprestimoController:
    @staticmethod
    def store():
        try:
            # Validação
            cliente_id = request.form.get('cliente')
            referencia = request.form.get('referencia')
            valor_emprestimo = float(request.form.get('emprestimo'))
            num_prestacoes = int(request.form.get('prestacoes'))
            taxa = float(request.form.get('taxa'))
            dias = int(request.form.get('dias'))
            
            # Criar empréstimo
            emprestimo = Emprestimo(
                cliente_id=cliente_id,
                user_id=current_user.id,
                referencia=referencia,
                emprestimo=valor_emprestimo,
                prestacoes=num_prestacoes,
                taxa=taxa,
                dias=dias,
                situacao='Pendente'
            )
            db.session.add(emprestimo)
            db.session.flush()  # Para obter o ID
            
            # Registrar garantias
            num_garantias = int(request.form.get('inputGarantias', 0))
            for i in range(num_garantias):
                garantia = Garantia(
                    emprestimo_id=emprestimo.id,
                    descricao=request.form.get(f'descricao[{i}]'),
                    ano=int(request.form.get(f'ano[{i}]')),
                    valor=float(request.form.get(f'valor[{i}]'))
                )
                db.session.add(garantia)
            
            # Calcular prestações
            TAXA = taxa / 100
            AMCAPITAL = valor_emprestimo / num_prestacoes
            capital = valor_emprestimo
            
            # Juros fixos baseados no valor total do empréstimo
            JUROS_FIXOS = valor_emprestimo * TAXA
            VALOR_PAGAR_UNICO = JUROS_FIXOS + AMCAPITAL
            
            # Calcular datas mensalmente consecutivas
            hoje = date.today()
            dia_mes = min(dias, 28)  # Limita a 28 para evitar problemas com fevereiro
            
            ano_atual = hoje.year
            mes_atual = hoje.month
            
            # Verifica se o dia já passou neste mês
            if hoje.day >= dia_mes:
                mes_atual += 1
                if mes_atual > 12:
                    mes_atual = 1
                    ano_atual += 1
            
            # Define a data da primeira prestação
            ultimo_dia_mes = monthrange(ano_atual, mes_atual)[1]
            dia_final = min(dia_mes, ultimo_dia_mes)
            data_atual = date(ano_atual, mes_atual, dia_final)
            
            # Criar prestações
            for i in range(1, num_prestacoes + 1):
                juros = JUROS_FIXOS
                valor_prestacao = VALOR_PAGAR_UNICO
                
                if i > 1:
                    # Adiciona 1 mês
                    if mes_atual == 12:
                        mes_atual = 1
                        ano_atual += 1
                    else:
                        mes_atual += 1
                    
                    ultimo_dia_mes = monthrange(ano_atual, mes_atual)[1]
                    dia_final = min(dia_mes, ultimo_dia_mes)
                    data_atual = date(ano_atual, mes_atual, dia_final)
                
                prestacao = Prestacao(
                    emprestimo_id=emprestimo.id,
                    numero=i,
                    capital=round(capital, 2),
                    taxa=TAXA,
                    juros=round(juros, 2),
                    AmCapital=round(AMCAPITAL, 2),
                    opcao1=round(valor_prestacao, 2),
                    opcao2=round(valor_prestacao, 2),
                    dataPrevista=data_atual,
                    estado='Pendente'
                )
                db.session.add(prestacao)
                capital -= AMCAPITAL
            
            # Registrar contabilidade
            if current_user.colaborador and current_user.colaborador.filiacao:
                filiacao = current_user.colaborador.filiacao
                novo_saldo = float(filiacao.saldo) - valor_emprestimo
                
                contabilidade = Contabilidade(
                    emprestimo_id=emprestimo.id,
                    descricao=f'Emprestimo nº conta {emprestimo.id}',
                    credito=valor_emprestimo,
                    saldo=novo_saldo
                )
                db.session.add(contabilidade)
                
                filiacao.saldo = novo_saldo
                db.session.add(filiacao)
            
            db.session.commit()
            
            flash(f'Registado com sucesso, conta nº {emprestimo.id}', 'success')
            return redirect(url_for('emprestimos.create'))
        except Exception as e:
            db.session.rollback()
            flash(f'Erro ao registrar empréstimo: {str(e)}', 'error')
            return redirect(url_for('emprestimos.create'))
    
    @staticmethod
    def get_data_emprestimo():
        try:
            conta_id = request.form.get('conta') or request.json.get('conta')
            taxa_multa = float(request.form.get('taxa', 0) or request.json.get('taxa', 0))
            
            emprestimo = Emprestimo.query.get(conta_id)
            
            if not emprestimo:
                return jsonify({
                    'success': False,
                    'message': 'Por favor verifique o número da conta!'
                }), 404
            
            total = float(emprestimo.total) + float(emprestimo.emprestimo)
            saldo_anterior = total - float(emprestimo.saldoanterior)
            
            cliente = emprestimo.cliente
            data_prestacoes = [{
                'id': p.id,
                'numero': p.numero,
                'capital': float(p.capital),
                'juros': float(p.juros),
                'valor': float(p.opcao1),
                'dataPrevista': p.dataPrevista.strftime('%Y-%m-%d'),
                'estado': p.estado
            } for p in emprestimo.prestacoes_rel]
            
            data_cliente = {
                'numero': cliente.id,
                'nome': cliente.nome_completo,
                'telefone': cliente.telefone1,
                'referencia': len(cliente.emprestimos)
            }
            
            if emprestimo.actual:
                prestacao_atual = emprestimo.actual
                taxa_multa = taxa_multa / 100
                multa = taxa_multa * float(prestacao_atual.opcao1) * prestacao_atual.atraso
                saldo_actual = saldo_anterior - float(prestacao_atual.opcao1)
                
                data_prestacao = {
                    'id': prestacao_atual.id,
                    'numero': prestacao_atual.numero,
                    'atraso': prestacao_atual.atraso,
                    'multa': round(multa, 2),
                    'vPagar': round(multa + float(prestacao_atual.opcao1), 2),
                    'vTPagar': round(total, 2),
                    'vCapital': float(emprestimo.emprestimo),
                    'vPrestacao': float(prestacao_atual.opcao1),
                    'saldoAnterior': round(saldo_anterior, 2),
                    'saldoActual': round(saldo_actual, 2)
                }
                
                return jsonify({
                    'success': True,
                    'estado': True,
                    'message': {
                        'cliente': data_cliente,
                        'prestacao': data_prestacao,
                        'prestacoes': data_prestacoes
                    }
                })
            else:
                data_prestacao = {
                    'vPagar': 0,
                    'vTPagar': round(total, 2),
                    'vCapital': float(emprestimo.emprestimo),
                    'vPrestacao': 0,
                    'saldoAnterior': round(saldo_anterior, 2),
                    'saldoActual': 0
                }
                
                return jsonify({
                    'success': True,
                    'estado': False,
                    'message': {
                        'cliente': data_cliente,
                        'prestacao': data_prestacao,
                        'prestacoes': data_prestacoes
                    }
                })
        except Exception as e:
            return jsonify({
                'success': False,
                'message': f'Erro: {str(e)}'
            }), 500
    
    @staticmethod
    def destroy(emprestimo_id):
        try:
            emprestimo = Emprestimo.query.get_or_404(emprestimo_id)
            
            if not emprestimo.candelete:
                flash('Não é possível remover empréstimo com prestações pagas.', 'error')
                return redirect(url_for('emprestimos.index'))
            
            # Restaurar saldo da filiação
            if current_user.colaborador and current_user.colaborador.filiacao:
                filiacao = current_user.colaborador.filiacao
                filiacao.saldo = float(filiacao.saldo) + float(emprestimo.emprestimo)
                db.session.add(filiacao)
            
            db.session.delete(emprestimo)
            db.session.commit()
            
            flash('Removido com sucesso!', 'success')
            return redirect(url_for('emprestimos.index'))
        except Exception as e:
            db.session.rollback()
            flash(f'Erro ao remover: {str(e)}', 'error')
            return redirect(url_for('emprestimos.index'))
