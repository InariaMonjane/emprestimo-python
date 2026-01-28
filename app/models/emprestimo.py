from datetime import datetime, date
from app import db
from sqlalchemy import func

class Emprestimo(db.Model):
    __tablename__ = 'emprestimos'
    
    id = db.Column(db.Integer, primary_key=True)
    cliente_id = db.Column(db.Integer, db.ForeignKey('clientes.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    referencia = db.Column(db.Integer, nullable=False)
    emprestimo = db.Column(db.Numeric(10, 2), nullable=False)
    prestacoes = db.Column(db.Integer, nullable=False)
    taxa = db.Column(db.Numeric(5, 2), nullable=False)
    dias = db.Column(db.Integer, nullable=False)
    situacao = db.Column(db.Enum('Pendente', 'Andamento', 'Pago', name='situacao_enum'), 
                        default='Pendente', nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    prestacoes_rel = db.relationship('Prestacao', backref='emprestimo', lazy=True, 
                                    cascade='all, delete-orphan', order_by='Prestacao.numero')
    garantias = db.relationship('Garantia', backref='emprestimo', lazy=True, 
                               cascade='all, delete-orphan')
    contabilidades = db.relationship('Contabilidade', backref='emprestimo', lazy=True)
    
    @property
    def actual(self):
        """Retorna a próxima prestação pendente"""
        return Prestacao.query.filter_by(
            emprestimo_id=self.id, 
            estado='Pendente'
        ).order_by(Prestacao.numero).first()
    
    @property
    def total(self):
        """Total de juros de todas as prestações"""
        return float(Prestacao.query.filter_by(emprestimo_id=self.id)
                    .with_entities(func.sum(Prestacao.juros)).scalar() or 0)
    
    @property
    def saldoanterior(self):
        """Soma dos pagamentos realizados"""
        return float(Prestacao.query.filter_by(
            emprestimo_id=self.id, 
            estado='Pago'
        ).with_entities(func.sum(Prestacao.opcao1)).scalar() or 0)
    
    @property
    def candelete(self):
        """Verifica se pode deletar (nenhuma prestação paga)"""
        return not Prestacao.query.filter_by(
            emprestimo_id=self.id, 
            estado='Pago'
        ).first()
    
    def __repr__(self):
        return f'<Emprestimo {self.id} - Cliente {self.cliente_id}>'

class Prestacao(db.Model):
    __tablename__ = 'prestacaos'
    
    id = db.Column(db.Integer, primary_key=True)
    emprestimo_id = db.Column(db.Integer, db.ForeignKey('emprestimos.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    numero = db.Column(db.Integer, nullable=False)
    capital = db.Column(db.Numeric(10, 2), nullable=False)
    taxa = db.Column(db.Numeric(5, 2), nullable=False)
    juros = db.Column(db.Numeric(10, 2), nullable=False)
    AmCapital = db.Column(db.Numeric(10, 2), nullable=False)  # Amortização do Capital
    opcao1 = db.Column(db.Numeric(10, 2), nullable=False)
    opcao2 = db.Column(db.Numeric(10, 2), nullable=False)
    dataPrevista = db.Column(db.Date, nullable=False)
    estado = db.Column(db.Enum('Pendente', 'Pago', name='estado_enum'), 
                      default='Pendente', nullable=False)
    vMulta = db.Column(db.Numeric(10, 2), default=0.00, nullable=False)
    dataPagamento = db.Column(db.Date, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    contabilidades = db.relationship('Contabilidade', backref='prestacao', lazy=True)
    
    @property
    def atraso(self):
        """Calcula dias de atraso"""
        if self.estado == 'Pendente' and self.dataPrevista < date.today():
            return (date.today() - self.dataPrevista).days
        return 0
    
    @property
    def multa(self):
        """Calcula multa baseada no atraso (será calculada no controller)"""
        return 0
    
    def __repr__(self):
        return f'<Prestacao {self.numero} - Emprestimo {self.emprestimo_id}>'

class Garantia(db.Model):
    __tablename__ = 'garantias'
    
    id = db.Column(db.Integer, primary_key=True)
    emprestimo_id = db.Column(db.Integer, db.ForeignKey('emprestimos.id'), nullable=False)
    descricao = db.Column(db.String(255), nullable=False)
    ano = db.Column(db.Integer, nullable=False)
    valor = db.Column(db.Numeric(10, 2), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Garantia {self.descricao} - Emprestimo {self.emprestimo_id}>'
