from flask import redirect, url_for, flash, request, render_template
from werkzeug.security import generate_password_hash
from app import db
from app.models.user import User, Perfil
from app.models.colaborador import Colaborador
from app.models.contabilidade import Filiacao

class ColaboradorController:
    @staticmethod
    def index():
        colaboradores = Colaborador.query.all()
        filiacoes = Filiacao.query.all()
        return render_template('colaboradores.html', colaboradores=colaboradores, filiacoes=filiacoes)
    
    @staticmethod
    def store():
        try:
            email = request.form.get('email')
            nome = request.form.get('nome')
            apelido = request.form.get('apelido')
            sucursal = request.form.get('sucursal')  # filiacao_id
            
            if not all([email, nome, apelido, sucursal]):
                flash('Por favor, preencha todos os campos.', 'error')
                return redirect(url_for('colaborador.index'))
            
            # Verificar se o email já existe
            user_existente = User.query.filter_by(email=email).first()
            if user_existente:
                flash(f'{email} já possui conta!', 'error')
                return redirect(url_for('colaborador.index'))
            
            # Buscar perfil de usuário (não admin)
            perfil_usuario = Perfil.query.filter_by(nome='Usuário').first()
            if not perfil_usuario:
                # Criar perfil se não existir
                perfil_usuario = Perfil(nome='Usuário')
                db.session.add(perfil_usuario)
                db.session.flush()
            
            # Criar usuário
            novo_usuario = User(
                email=email,
                nome=nome,
                apelido=apelido,
                perfil_id=perfil_usuario.id,
                password_hash=''  # Será definido abaixo
            )
            novo_usuario.set_password('password')  # Senha padrão
            
            db.session.add(novo_usuario)
            db.session.flush()
            
            # Criar colaborador
            colaborador = Colaborador(
                user_id=novo_usuario.id,
                filiacao_id=int(sucursal)
            )
            
            db.session.add(colaborador)
            db.session.commit()
            
            flash(f'{nome} registado com sucesso!', 'success')
            return redirect(url_for('colaborador.index'))
        except Exception as e:
            db.session.rollback()
            flash(f'Erro ao registrar colaborador: {str(e)}', 'error')
            return redirect(url_for('colaborador.index'))
    
    @staticmethod
    def show_change_password():
        return render_template('changePassword.html')
    
    @staticmethod
    def change_password():
        from flask_login import current_user
        
        senha_atual = request.form.get('senha')
        nova_senha = request.form.get('nova_senha')
        confirmar_senha = request.form.get('confirmar_nova_senha')
        
        if not all([senha_atual, nova_senha, confirmar_senha]):
            flash('Por favor, preencha todos os campos.', 'error')
            return redirect(url_for('colaborador.show_change_password'))
        
        if len(nova_senha) < 8 or len(nova_senha) > 12:
            flash('A nova senha deve ter entre 8 e 12 caracteres.', 'error')
            return redirect(url_for('colaborador.show_change_password'))
        
        if nova_senha != confirmar_senha:
            flash('As senhas não coincidem.', 'error')
            return redirect(url_for('colaborador.show_change_password'))
        
        if not current_user.check_password(senha_atual):
            flash('Senha atual incorreta!', 'error')
            return redirect(url_for('colaborador.show_change_password'))
        
        try:
            current_user.set_password(nova_senha)
            db.session.commit()
            flash('Senha alterada com sucesso!', 'success')
            return redirect(url_for('colaborador.show_change_password'))
        except Exception as e:
            db.session.rollback()
            flash(f'Erro ao alterar senha: {str(e)}', 'error')
            return redirect(url_for('colaborador.show_change_password'))
