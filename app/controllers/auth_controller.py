from flask import redirect, url_for, flash, request
from flask_login import login_user
from app import db
from app.models.user import User

class AuthController:
    @staticmethod
    def login():
        email = request.form.get('email')
        password = request.form.get('password')
        remember = bool(request.form.get('remember'))
        
        if not email or not password:
            flash('Por favor, preencha todos os campos.', 'error')
            return redirect(url_for('auth.login'))
        
        user = User.query.filter_by(email=email).first()
        
        if user and user.check_password(password):
            login_user(user, remember=remember)
            next_page = request.args.get('next')
            if not next_page or not next_page.startswith('/'):
                next_page = url_for('main.index')
            flash(f'Bem-vindo, {user.nome}!', 'success')
            return redirect(next_page)
        else:
            flash('Email ou senha inválidos.', 'error')
            return redirect(url_for('auth.login'))
    
    @staticmethod
    def password_reset_request():
        email = request.form.get('email')
        
        if not email:
            flash('Por favor, informe seu email.', 'error')
            return redirect(url_for('auth.password_reset_request'))
        
        user = User.query.filter_by(email=email).first()
        
        if user:
            # Aqui você implementaria o envio de email
            # Por enquanto, apenas mostra mensagem
            flash('Se o email existir, você receberá um link de recuperação.', 'info')
        else:
            # Por segurança, não revela se o email existe
            flash('Se o email existir, você receberá um link de recuperação.', 'info')
        
        return redirect(url_for('auth.password_reset_request'))
