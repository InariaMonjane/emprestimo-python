from datetime import datetime
from app import db

class Filiacao(db.Model):
    __tablename__ = 'filiacaos'
    
    id = db.Column(db.Integer, primary_key=True)
    localizacao = db.Column(db.String(255), nullable=False)
    saldo = db.Column(db.Numeric(10, 2), default=0.00, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    colaboradores = db.relationship('Colaborador', backref='filiacao', lazy=True)
    
    def __repr__(self):
        return f'<Filiacao {self.localizacao}>'

class Contabilidade(db.Model):
    __tablename__ = 'contabilidades'
    
    id = db.Column(db.Integer, primary_key=True)
    emprestimo_id = db.Column(db.Integer, db.ForeignKey('emprestimos.id'), nullable=True)
    prestacao_id = db.Column(db.Integer, db.ForeignKey('prestacaos.id'), nullable=True)
    descricao = db.Column(db.String(255), nullable=False)
    debito = db.Column(db.Numeric(10, 2), default=0.00, nullable=False)
    credito = db.Column(db.Numeric(10, 2), default=0.00, nullable=False)
    saldo = db.Column(db.Numeric(10, 2), default=0.00, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Contabilidade {self.descricao}>'
