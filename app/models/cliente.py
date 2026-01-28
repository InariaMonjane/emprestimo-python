from datetime import datetime
from app import db

class Cliente(db.Model):
    __tablename__ = 'clientes'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    entidade = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    processo = db.Column(db.String(100), nullable=False)
    solicitacao = db.Column(db.String(100), nullable=False)
    situacao = db.Column(db.String(50), nullable=False)
    nome = db.Column(db.String(100), nullable=False)
    apelido = db.Column(db.String(100), nullable=False)
    aniversario = db.Column(db.Date, nullable=False)
    bi = db.Column(db.String(13), nullable=False)
    validade = db.Column(db.Date, nullable=False)
    nuit = db.Column(db.String(9), nullable=False)
    telefone1 = db.Column(db.String(20), nullable=False)
    telefone2 = db.Column(db.String(20), nullable=True)
    genero = db.Column(db.Enum('Masculino', 'Feminino', name='genero_enum'), nullable=False)
    endereco = db.Column(db.String(255), nullable=False)
    banco = db.Column(db.String(100), nullable=True)
    numeroconta = db.Column(db.String(50), nullable=True)
    observacao = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    emprestimos = db.relationship('Emprestimo', backref='cliente', lazy=True, cascade='all, delete-orphan')
    
    @property
    def nome_completo(self):
        return f'{self.nome} {self.apelido}'
    
    def __repr__(self):
        return f'<Cliente {self.nome_completo}>'
