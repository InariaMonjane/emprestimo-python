from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_migrate import Migrate
from config import Config

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.login_message = 'Por favor, faça login para acessar esta página.'
login_manager.login_message_category = 'info'

@login_manager.user_loader
def load_user(user_id):
    from app.models.user import User
    return User.query.get(int(user_id))

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    
    # Register blueprints
    from app.routes.auth import bp as auth_bp
    app.register_blueprint(auth_bp, url_prefix='/auth')
    
    from app.routes.main import bp as main_bp
    app.register_blueprint(main_bp)
    
    from app.routes.clientes import bp as clientes_bp
    app.register_blueprint(clientes_bp, url_prefix='/balcao/entidade')
    
    from app.routes.emprestimos import bp as emprestimos_bp
    app.register_blueprint(emprestimos_bp, url_prefix='/emprestimos')
    
    from app.routes.caixa import bp as caixa_bp
    app.register_blueprint(caixa_bp, url_prefix='/caixa')
    
    from app.routes.simulador import bp as simulador_bp
    app.register_blueprint(simulador_bp, url_prefix='/balcao/simulador')
    
    from app.routes.admin import bp as admin_bp
    app.register_blueprint(admin_bp, url_prefix='/admin')
    
    from app.routes.despesas import bp as despesas_bp
    app.register_blueprint(despesas_bp, url_prefix='/despesas')
    
    from app.routes.presenca import bp as presenca_bp
    app.register_blueprint(presenca_bp)
    
    from app.routes.filiacao import bp as filiacao_bp
    app.register_blueprint(filiacao_bp, url_prefix='/filiacao')
    
    from app.routes.colaborador import bp as colaborador_bp
    app.register_blueprint(colaborador_bp)
    
    from app.routes.contabilidade import bp as contabilidade_bp
    app.register_blueprint(contabilidade_bp, url_prefix='/contabilidade')
    
    @app.route('/healthz')
    def healthz():
        return {'status': 'ok'}, 200
    
    return app
