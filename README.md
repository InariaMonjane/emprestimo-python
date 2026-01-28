# Sistema de Empréstimos - Python/PostgreSQL

Sistema completo de gestão de empréstimos desenvolvido em Python com Flask e PostgreSQL, replicando todas as funcionalidades do sistema original em Laravel.

## 🚀 Deploy Rápido

Para fazer deploy no Railway, consulte:
- **[DEPLOY_RAILWAY.md](DEPLOY_RAILWAY.md)** - Guia completo de deploy
- **[SETUP_GIT.md](SETUP_GIT.md)** - Como inicializar Git e criar repositório

## Funcionalidades

- ✅ Autenticação de usuários com perfis e permissões
- ✅ Gestão completa de clientes/entidades
- ✅ Criação e gestão de empréstimos
- ✅ Cálculo automático de prestações com juros fixos
- ✅ Sistema de garantias vinculadas aos empréstimos
- ✅ Gestão de pagamentos e multas
- ✅ Controle de prestações em atraso (mora)
- ✅ Simulador de empréstimos
- ✅ Dashboard com gráficos e estatísticas
- ✅ Contabilidade e controle de saldo por filiação
- ✅ Interface web moderna e responsiva

## Requisitos

- Python 3.8+
- PostgreSQL 12+
- pip (gerenciador de pacotes Python)

## Instalação

1. **Clone ou navegue até o diretório do projeto:**
```bash
cd emprestimo_python
```

2. **Crie um ambiente virtual:**
```bash
python3 -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate
```

3. **Instale as dependências:**
```bash
pip install -r requirements.txt
```

4. **Configure o banco de dados PostgreSQL:**
   - Crie um banco de dados PostgreSQL:
   ```sql
   CREATE DATABASE emprestimo_db;
   ```

5. **Configure as variáveis de ambiente:**
   - Copie o arquivo `.env.example` para `.env`:
   ```bash
   cp .env.example .env
   ```
   - Edite o arquivo `.env` com suas configurações:
   ```
   DATABASE_URL=postgresql://usuario:senha@localhost:5432/emprestimo_db
   SECRET_KEY=sua-chave-secreta-aqui
   ```

6. **Inicialize o banco de dados:**
```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

7. **Crie os dados iniciais (perfis, usuário admin):**
```bash
python init_db.py
```

## Executando a Aplicação

```bash
python run.py
```

A aplicação estará disponível em `http://localhost:5000`

## Estrutura do Projeto

```
emprestimo_python/
├── app/
│   ├── __init__.py          # Inicialização da aplicação Flask
│   ├── models/              # Modelos SQLAlchemy
│   │   ├── user.py
│   │   ├── cliente.py
│   │   ├── emprestimo.py
│   │   └── ...
│   ├── controllers/         # Lógica de negócio
│   │   ├── auth_controller.py
│   │   ├── cliente_controller.py
│   │   ├── emprestimo_controller.py
│   │   └── ...
│   ├── routes/              # Rotas/Blueprints
│   │   ├── auth.py
│   │   ├── main.py
│   │   ├── clientes.py
│   │   └── ...
│   └── templates/          # Templates Jinja2
│       ├── layouts/
│       ├── auth/
│       ├── emprestimo/
│       └── ...
├── migrations/              # Migrações do banco de dados
├── config.py                # Configurações
├── run.py                   # Arquivo principal
└── requirements.txt         # Dependências Python
```

## Modelos de Dados

- **Users**: Usuários do sistema com perfis
- **Clientes**: Clientes/entidades que solicitam empréstimos
- **Emprestimos**: Empréstimos registrados
- **Prestacoes**: Prestações de cada empréstimo
- **Garantias**: Garantias vinculadas aos empréstimos
- **Contabilidade**: Registros contábeis (débitos e créditos)
- **Filiacoes**: Filiações com saldo
- **Colaboradores**: Colaboradores vinculados a filiações

## Cálculo de Prestações

O sistema utiliza **juros fixos** baseados no valor total do empréstimo:
- Juros fixos = Valor do empréstimo × Taxa
- Valor de cada prestação = Juros fixos + Amortização do capital
- As prestações são calculadas mensalmente no dia especificado

## Desenvolvimento

Para desenvolvimento, ative o modo debug no arquivo `.env`:
```
FLASK_DEBUG=1
```

## Licença

Este projeto é uma replicação do sistema original em Laravel para Python/PostgreSQL.
