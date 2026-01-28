from datetime import datetime
from app import db

class Presenca(db.Model):
    __tablename__ = 'presencas'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    observacao = db.Column(db.Text, nullable=True)
    estado = db.Column(db.Enum('Entrada', 'Saída', name='estado_presenca_enum'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = db.relationship('User', backref='presencas', lazy=True)
    
    def __repr__(self):
        return f'<Presenca {self.estado} - User {self.user_id}>'
