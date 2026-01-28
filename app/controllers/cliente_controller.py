from flask import redirect, url_for, flash, request, jsonify
from flask_login import current_user
from app import db
from app.models.cliente import Cliente
from datetime import datetime

class ClienteController:
    @staticmethod
    def store():
        try:
            # Validação básica
            email = request.form.get('email')
            if Cliente.query.filter_by(email=email).first():
                flash(f'{email} já foi registrado!', 'error')
                return redirect(url_for('clientes.create'))
            
            cliente = Cliente(
                user_id=current_user.id,
                entidade=request.form.get('tipo_de_entidade'),
                email=email,
                processo=request.form.get('processo'),
                solicitacao=request.form.get('solicitacao'),
                situacao=request.form.get('situacao'),
                nome=request.form.get('nome'),
                apelido=request.form.get('apelido'),
                aniversario=datetime.strptime(request.form.get('aniversario'), '%Y-%m-%d').date(),
                bi=request.form.get('bi'),
                validade=datetime.strptime(request.form.get('validade'), '%Y-%m-%d').date(),
                nuit=request.form.get('nuit'),
                telefone1=request.form.get('telefone_1'),
                telefone2=request.form.get('telefone_2') or None,
                genero=request.form.get('genero'),
                endereco=request.form.get('endereco'),
                banco=request.form.get('banco') or None,
                numeroconta=request.form.get('conta') or None,
                observacao=request.form.get('observacao') or None
            )
            
            db.session.add(cliente)
            db.session.commit()
            
            flash(f'{cliente.nome} {cliente.apelido} foi registrado com sucesso!', 'success')
            return redirect(url_for('clientes.create'))
        except Exception as e:
            db.session.rollback()
            flash(f'Erro ao registrar cliente: {str(e)}', 'error')
            return redirect(url_for('clientes.create'))
    
    @staticmethod
    def get_data_client():
        cliente_id = request.form.get('cliente') or request.json.get('cliente')
        cliente = Cliente.query.get(cliente_id)
        
        if cliente:
            return jsonify({
                'success': True,
                'message': {
                    'id': cliente.id,
                    'bi': cliente.bi,
                    'nome': cliente.nome,
                    'apelido': cliente.apelido,
                    'referencia': len(cliente.emprestimos) + 1
                }
            })
        else:
            return jsonify({
                'success': False,
                'message': 'Cliente não encontrado!'
            }), 404
