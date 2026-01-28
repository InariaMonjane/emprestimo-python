from flask import render_template
from app.models.contabilidade import Contabilidade

class ContabilidadeController:
    @staticmethod
    def index():
        registos = Contabilidade.query.order_by(Contabilidade.id.desc()).all()
        return render_template('contabilidade/index.html', registos=registos)
