# 🚀 Guia Completo de Deploy no Railway (Free Tier)

Este guia fornece instruções passo a passo para fazer o deploy do Sistema de Empréstimos no Railway usando o plano gratuito.

## 📋 Pré-requisitos

- Conta no GitHub (gratuita)
- Conta no Railway (gratuita)
- Git instalado no seu computador
- Python 3.8+ instalado localmente (para testes)

---

## 📝 PARTE 1: Preparar o Repositório Git

### Passo 1.1: Inicializar o Git no Projeto

Abra o terminal na pasta do projeto e execute:

```bash
cd /Users/apple/Documents/Code2025/emprestimo_python
git init
```

### Passo 1.2: Adicionar todos os arquivos

```bash
git add .
```

### Passo 1.3: Fazer o primeiro commit

```bash
git commit -m "Initial commit: Sistema de Empréstimos Python/PostgreSQL"
```

### Passo 1.4: Criar repositório no GitHub

1. Acesse [GitHub.com](https://github.com) e faça login
2. Clique no botão **"+"** no canto superior direito
3. Selecione **"New repository"**
4. Preencha:
   - **Repository name**: `emprestimo-python` (ou outro nome de sua escolha)
   - **Description**: "Sistema de Empréstimos desenvolvido em Python/Flask com PostgreSQL"
   - **Visibility**: Escolha **Public** (gratuito) ou **Private**
   - **NÃO marque** "Initialize with README" (já temos arquivos)
5. Clique em **"Create repository"**

### Passo 1.5: Conectar o repositório local ao GitHub

Após criar o repositório, o GitHub mostrará comandos. Execute no terminal:

```bash
git remote add origin https://github.com/SEU_USUARIO/emprestimo-python.git
git branch -M main
git push -u origin main
```

**Nota**: Substitua `SEU_USUARIO` pelo seu nome de usuário do GitHub.

Se pedir autenticação:
- **Username**: Seu usuário do GitHub
- **Password**: Use um **Personal Access Token** (não a senha da conta)
  - Para criar: GitHub → Settings → Developer settings → Personal access tokens → Generate new token
  - Permissões: `repo` (todas)

---

## 🚂 PARTE 2: Configurar Railway

### Passo 2.1: Criar conta no Railway

1. Acesse [railway.app](https://railway.app)
2. Clique em **"Login"** ou **"Start a New Project"**
3. Escolha **"Login with GitHub"**
4. Autorize o Railway a acessar seus repositórios

### Passo 2.2: Criar novo projeto

1. No dashboard do Railway, clique em **"New Project"**
2. Selecione **"Deploy from GitHub repo"**
3. Escolha o repositório `emprestimo-python` que você acabou de criar
4. Clique em **"Deploy Now"**

### Passo 2.3: Adicionar banco de dados PostgreSQL

1. No projeto criado, clique em **"+ New"**
2. Selecione **"Database"**
3. Escolha **"Add PostgreSQL"**
4. O Railway criará automaticamente um banco PostgreSQL

### Passo 2.4: Configurar variáveis de ambiente

1. No projeto, clique no serviço da aplicação (não o banco)
2. Vá na aba **"Variables"**
3. Adicione as seguintes variáveis:

```
DATABASE_URL=${{Postgres.DATABASE_URL}}
SECRET_KEY=seu-secret-key-super-seguro-aqui-mude-isso
FLASK_APP=run.py
FLASK_ENV=production
```

**Importante**: 
- `DATABASE_URL` será preenchido automaticamente pelo Railway
- `SECRET_KEY`: Gere uma chave segura (pode usar: `python -c "import secrets; print(secrets.token_hex(32))"`)

### Passo 2.5: Configurar o build e start

O Railway detecta automaticamente o `Procfile`, mas vamos garantir:

1. Na aba **"Settings"** do serviço
2. Verifique:
   - **Build Command**: (deixe vazio ou `pip install -r requirements.txt`)
   - **Start Command**: `gunicorn run:app` (já está no Procfile)

---

## 🔧 PARTE 3: Ajustar Código para Produção

### Passo 3.1: Atualizar run.py para produção

O arquivo `run.py` já está configurado, mas vamos garantir que funcione com Gunicorn:

```python
# run.py já está correto, mas verifique se tem:
from app import create_app

app = create_app()

if __name__ == '__main__':
    app.run(debug=False)
```

### Passo 3.2: Configurar porta dinâmica

O Railway fornece a porta via variável de ambiente. Vamos atualizar o `run.py`:

**Arquivo já está correto**, mas se precisar ajustar:

```python
import os
from app import create_app

app = create_app()

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
```

### Passo 3.3: Atualizar config.py para produção

Verifique se o `config.py` está usando variáveis de ambiente corretamente (já está configurado).

---

## 🗄️ PARTE 4: Configurar Banco de Dados

### Passo 4.1: Executar migrações

Após o deploy, você precisa executar as migrações. No Railway:

1. Vá na aba **"Deployments"**
2. Clique nos **"..."** (três pontos) do último deploy
3. Selecione **"View Logs"**
4. Ou use o **Railway CLI**:

```bash
# Instalar Railway CLI
npm i -g @railway/cli

# Login
railway login

# Link ao projeto
railway link

# Executar migrações
railway run flask db upgrade

# Inicializar dados básicos
railway run python init_db.py
```

### Passo 4.2: Alternativa via Terminal do Railway

1. No dashboard, clique no serviço
2. Vá em **"Settings"** → **"Generate Domain"** (para ter URL)
3. Use o **Railway CLI** ou o terminal web do Railway

---

## 🌐 PARTE 5: Configurar Domínio

### Passo 5.1: Gerar domínio público

1. No serviço da aplicação, vá em **"Settings"**
2. Clique em **"Generate Domain"**
3. O Railway gerará uma URL como: `seu-projeto.up.railway.app`

### Passo 5.2: (Opcional) Domínio customizado

No plano free, você pode usar domínio customizado:
1. Em **"Settings"** → **"Custom Domain"**
2. Adicione seu domínio
3. Configure os DNS conforme instruções

---

## ✅ PARTE 6: Verificar Deploy

### Passo 6.1: Testar a aplicação

1. Acesse a URL gerada pelo Railway
2. Teste o endpoint de health: `https://seu-projeto.up.railway.app/healthz`
3. Deve retornar: `{"status": "ok"}`

### Passo 6.2: Verificar logs

1. No Railway, vá em **"Deployments"**
2. Clique no último deploy
3. Veja os logs para verificar erros

### Passo 6.3: Primeiro acesso

1. Acesse a URL da aplicação
2. Faça login com:
   - **Email**: `admin@example.com`
   - **Senha**: `admin123`
3. **IMPORTANTE**: Altere a senha imediatamente!

---

## 🔄 PARTE 7: Atualizações Futuras

### Como fazer deploy de atualizações:

```bash
# No diretório do projeto
git add .
git commit -m "Descrição das alterações"
git push origin main
```

O Railway detecta automaticamente o push e faz o redeploy!

---

## 🐛 Solução de Problemas Comuns

### Erro: "No module named 'app'"

**Solução**: Verifique se o `Procfile` está correto:
```
web: gunicorn run:app
```

### Erro: "Database connection failed"

**Solução**: 
1. Verifique se a variável `DATABASE_URL` está configurada
2. Use `${{Postgres.DATABASE_URL}}` no Railway

### Erro: "Port already in use"

**Solução**: O Railway gerencia a porta automaticamente. Não defina PORT manualmente.

### Migrações não executadas

**Solução**: Execute manualmente via Railway CLI:
```bash
railway run flask db upgrade
```

### Aplicação não inicia

**Solução**: 
1. Verifique os logs no Railway
2. Confirme que `requirements.txt` está completo
3. Verifique se `Procfile` existe e está correto

---

## 📊 Monitoramento (Free Tier)

O Railway Free Tier inclui:
- ✅ 500 horas de uso por mês
- ✅ $5 de crédito grátis
- ✅ Deploy automático via Git
- ✅ Logs em tempo real
- ✅ PostgreSQL gratuito (com limites)

**Limitações**:
- Aplicação "dorme" após 5 minutos de inatividade (primeira requisição pode ser lenta)
- 512MB RAM
- 1GB storage

---

## 🔐 Segurança

### Checklist de Segurança:

- [ ] Alterar `SECRET_KEY` para um valor seguro
- [ ] Alterar senha do admin após primeiro login
- [ ] Não commitar arquivo `.env` (já está no .gitignore)
- [ ] Usar HTTPS (Railway fornece automaticamente)
- [ ] Revisar permissões de acesso

---

## 📞 Suporte

- **Railway Docs**: https://docs.railway.app
- **Railway Discord**: https://discord.gg/railway
- **GitHub Issues**: Abra uma issue no seu repositório

---

## 🎉 Pronto!

Seu sistema está no ar! Acesse a URL fornecida pelo Railway e comece a usar.

**Lembre-se**:
1. Executar migrações após primeiro deploy
2. Inicializar dados básicos (`init_db.py`)
3. Alterar senha do admin
4. Configurar domínio customizado (opcional)

---

## 📝 Resumo dos Comandos Git

```bash
# Inicializar Git
git init

# Adicionar arquivos
git add .

# Primeiro commit
git commit -m "Initial commit: Sistema de Empréstimos"

# Adicionar remote (substitua SEU_USUARIO)
git remote add origin https://github.com/SEU_USUARIO/emprestimo-python.git

# Renomear branch para main
git branch -M main

# Enviar para GitHub
git push -u origin main

# Para futuras atualizações
git add .
git commit -m "Descrição das mudanças"
git push origin main
```

---

**Boa sorte com o deploy! 🚀**
