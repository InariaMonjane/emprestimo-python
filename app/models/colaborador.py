from datetime import datetime
from app import db

class Colaborador(db.Model):
    __tablename__ = 'colaboradors'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, unique=True)
    filiacao_id = db.Column(db.Integer, db.ForeignKey('filiacaos.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Colaborador {self.user_id}>'
