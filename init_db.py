"""
Script para inicializar o banco de dados com dados básicos
"""
from app import create_app, db
from app.models.user import User, Perfil
from app.models.contabilidade import Filiacao
from app.models.colaborador import Colaborador

app = create_app()

with app.app_context():
    # Criar tabelas
    db.create_all()
    
    # Criar perfis
    admin_perfil = Perfil.query.filter_by(nome='Administrador').first()
    if not admin_perfil:
        admin_perfil = Perfil(nome='Administrador')
        db.session.add(admin_perfil)
    
    user_perfil = Perfil.query.filter_by(nome='Usuário').first()
    if not user_perfil:
        user_perfil = Perfil(nome='Usuário')
        db.session.add(user_perfil)
    
    db.session.commit()
    
    # Criar filiação padrão
    filiacao = Filiacao.query.filter_by(localizacao='Principal').first()
    if not filiacao:
        filiacao = Filiacao(localizacao='Principal', saldo=0.00)
        db.session.add(filiacao)
        db.session.commit()
    
    # Criar usuário admin padrão
    admin = User.query.filter_by(email='admin@example.com').first()
    if not admin:
        admin = User(
            perfil_id=admin_perfil.id,
            nome='Administrador',
            apelido='Sistema',
            email='admin@example.com',
            password_hash=''  # Será definido abaixo
        )
        admin.set_password('admin123')  # Senha padrão - ALTERE EM PRODUÇÃO!
        db.session.add(admin)
        db.session.commit()
        
        # Criar colaborador para o admin
        colaborador = Colaborador(
            user_id=admin.id,
            filiacao_id=filiacao.id
        )
        db.session.add(colaborador)
        db.session.commit()
        
        print("✅ Usuário admin criado:")
        print("   Email: admin@example.com")
        print("   Senha: admin123")
        print("   ⚠️  ALTERE A SENHA EM PRODUÇÃO!")
    else:
        print("ℹ️  Usuário admin já existe")
    
    print("\n✅ Banco de dados inicializado com sucesso!")
