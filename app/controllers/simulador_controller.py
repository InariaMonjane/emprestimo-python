from flask import jsonify, request
from datetime import date
from calendar import monthrange

class SimuladorController:
    @staticmethod
    def start():
        try:
            valor_emprestimo = float(request.form.get('emprestimo') or request.json.get('emprestimo'))
            num_prestacoes = int(request.form.get('prestacoes') or request.json.get('prestacoes'))
            taxa = float(request.form.get('taxa') or request.json.get('taxa'))
            dias = int(request.form.get('dias') or request.json.get('dias'))
            
            TAXA = taxa / 100
            AMCAPITAL = valor_emprestimo / num_prestacoes
            capital = valor_emprestimo
            
            # Juros fixos baseados no valor total do empréstimo
            JUROS_FIXOS = valor_emprestimo * TAXA
            VALOR_PAGAR_UNICO = JUROS_FIXOS + AMCAPITAL
            
            # Calcular datas mensalmente consecutivas
            hoje = date.today()
            dia_mes = min(dias, 28)
            
            ano_atual = hoje.year
            mes_atual = hoje.month
            
            if hoje.day >= dia_mes:
                mes_atual += 1
                if mes_atual > 12:
                    mes_atual = 1
                    ano_atual += 1
            
            ultimo_dia_mes = monthrange(ano_atual, mes_atual)[1]
            dia_final = min(dia_mes, ultimo_dia_mes)
            data_atual = date(ano_atual, mes_atual, dia_final)
            
            emprestimo = []
            total_juros = 0
            
            for i in range(1, num_prestacoes + 1):
                juros = JUROS_FIXOS
                valor_prestacao = VALOR_PAGAR_UNICO
                
                if i > 1:
                    if mes_atual == 12:
                        mes_atual = 1
                        ano_atual += 1
                    else:
                        mes_atual += 1
                    
                    ultimo_dia_mes = monthrange(ano_atual, mes_atual)[1]
                    dia_final = min(dia_mes, ultimo_dia_mes)
                    data_atual = date(ano_atual, mes_atual, dia_final)
                
                linha = {
                    'capital': round(capital, 2),
                    'taxa': TAXA,
                    'juros': round(juros, 2),
                    'AmCapital': round(AMCAPITAL, 2),
                    'valorPrestacao': round(valor_prestacao, 2),
                    'dataPrevista': data_atual.strftime('%d-%m-%Y')
                }
                emprestimo.append(linha)
                capital -= AMCAPITAL
                total_juros += round(juros, 2)
            
            return jsonify({
                'success': True,
                'emprestimo': emprestimo,
                'valorPagar': round(VALOR_PAGAR_UNICO, 2),
                'totalJuros': total_juros,
                'totalCapital': valor_emprestimo,
                'totalPagar': num_prestacoes * round(VALOR_PAGAR_UNICO, 2)
            })
        except Exception as e:
            return jsonify({
                'success': False,
                'message': f'Erro: {str(e)}'
            }), 500
