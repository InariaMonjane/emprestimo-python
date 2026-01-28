from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
from app import db

class Perfil(db.Model):
    __tablename__ = 'perfils'
    
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(50), nullable=False, unique=True)
    users = db.relationship('User', backref='perfil', lazy=True)
    
    def __repr__(self):
        return f'<Perfil {self.nome}>'

class User(UserMixin, db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    perfil_id = db.Column(db.Integer, db.ForeignKey('perfils.id'), nullable=False)
    nome = db.Column(db.String(100), nullable=False)
    apelido = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    email_verified_at = db.Column(db.DateTime, nullable=True)
    password_hash = db.Column(db.String(255), nullable=False)
    remember_token = db.Column(db.String(100), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    clientes = db.relationship('Cliente', backref='user', lazy=True)
    emprestimos = db.relationship('Emprestimo', backref='user', lazy=True)
    prestacoes = db.relationship('Prestacao', backref='user', lazy=True)
    colaborador = db.relationship('Colaborador', backref='user', uselist=False, lazy=True)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def is_admin(self):
        return self.perfil and self.perfil.nome == 'Administrador'
    
    def __repr__(self):
        return f'<User {self.email}>'
