# 🚀 Guia Completo: Deploy no Railway (Free Tier)

Este é o guia passo a passo completo para fazer deploy do Sistema de Empréstimos no Railway usando o plano gratuito.

---

## 📋 Índice

1. [Pré-requisitos](#pré-requisitos)
2. [Parte 1: Inicializar Git](#parte-1-inicializar-git)
3. [Parte 2: Criar Repositório no GitHub](#parte-2-criar-repositório-no-github)
4. [Parte 3: Configurar Railway](#parte-3-configurar-railway)
5. [Parte 4: Configurar Banco de Dados](#parte-4-configurar-banco-de-dados)
6. [Parte 5: Executar Migrações](#parte-5-executar-migrações)
7. [Parte 6: Verificar Deploy](#parte-6-verificar-deploy)
8. [Solução de Problemas](#solução-de-problemas)

---

## ✅ Pré-requisitos

Antes de começar, você precisa ter:

- ✅ Conta no GitHub (gratuita)
- ✅ Conta no Railway (gratuita)
- ✅ Git instalado no seu computador
- ✅ Terminal/Command Prompt acessível

---

## 📦 PARTE 1: Inicializar Git

### Passo 1.1: Abrir Terminal

Abra o terminal (Terminal no Mac, PowerShell no Windows, ou qualquer terminal Linux).

### Passo 1.2: Navegar até o Projeto

```bash
cd /Users/apple/Documents/Code2025/emprestimo_python
```

### Passo 1.3: Inicializar Git

```bash
git init
```

Você verá: `Initialized empty Git repository in ...`

### Passo 1.4: Verificar Status

```bash
git status
```

Isso mostrará todos os arquivos que serão adicionados ao Git.

### Passo 1.5: Adicionar Arquivos

```bash
git add .
```

### Passo 1.6: Fazer Primeiro Commit

```bash
git commit -m "Initial commit: Sistema de Empréstimos Python/PostgreSQL"
```

---

## 🐙 PARTE 2: Criar Repositório no GitHub

### Passo 2.1: Acessar GitHub

1. Acesse [github.com](https://github.com)
2. Faça login na sua conta

### Passo 2.2: Criar Novo Repositório

1. Clique no botão **"+"** no canto superior direito
2. Selecione **"New repository"**

### Passo 2.3: Configurar Repositório

Preencha o formulário:

- **Repository name**: `emprestimo-python`
- **Description**: "Sistema de Empréstimos desenvolvido em Python/Flask com PostgreSQL"
- **Visibility**: 
  - ✅ **Public** (gratuito, qualquer um pode ver)
  - ⚠️ **Private** (gratuito, apenas você vê)
- ⚠️ **NÃO marque** nenhuma opção de inicialização (README, .gitignore, license)

### Passo 2.4: Criar Repositório

Clique em **"Create repository"**

### Passo 2.5: Conectar Repositório Local ao GitHub

Após criar, o GitHub mostrará instruções. Execute no terminal:

**⚠️ IMPORTANTE: Substitua `SEU_USUARIO` pelo seu nome de usuário do GitHub!**

```bash
git remote add origin https://github.com/SEU_USUARIO/emprestimo-python.git
git branch -M main
git push -u origin main
```

### Passo 2.6: Autenticação

Se pedir autenticação:

**Username**: Seu nome de usuário do GitHub

**Password**: Use um **Personal Access Token** (não sua senha!)

#### Como criar Personal Access Token:

1. Vá em: GitHub → **Settings** (ícone de engrenagem)
2. No menu lateral: **Developer settings**
3. Clique em **Personal access tokens** → **Tokens (classic)**
4. Clique em **Generate new token (classic)**
5. Dê um nome: `Railway Deploy`
6. Selecione escopo: **`repo`** (todas as permissões de repositório)
7. Clique em **Generate token**
8. **COPIE O TOKEN** (você não verá novamente!)
9. Use este token como senha quando o Git pedir

### Passo 2.7: Verificar

Acesse: `https://github.com/SEU_USUARIO/emprestimo-python`

Você deve ver todos os arquivos do projeto! ✅

---

## 🚂 PARTE 3: Configurar Railway

### Passo 3.1: Criar Conta no Railway

1. Acesse [railway.app](https://railway.app)
2. Clique em **"Login"** ou **"Start a New Project"**
3. Selecione **"Login with GitHub"**
4. Autorize o Railway a acessar seus repositórios GitHub

### Passo 3.2: Criar Novo Projeto

1. No dashboard do Railway, clique em **"New Project"**
2. Selecione **"Deploy from GitHub repo"**
3. Se necessário, autorize o Railway a acessar seus repositórios
4. Selecione o repositório `emprestimo-python`
5. Clique em **"Deploy Now"**

O Railway começará a fazer o build automaticamente!

### Passo 3.3: Adicionar Banco de Dados PostgreSQL

1. No projeto criado, você verá o serviço da aplicação
2. Clique em **"+ New"** (canto superior direito)
3. Selecione **"Database"**
4. Escolha **"Add PostgreSQL"**
5. O Railway criará automaticamente um banco PostgreSQL

### Passo 3.4: Configurar Variáveis de Ambiente

1. Clique no serviço da **aplicação** (não o banco de dados)
2. Vá na aba **"Variables"**
3. Clique em **"+ New Variable"**
4. Adicione as seguintes variáveis:

#### Variável 1: DATABASE_URL
- **Name**: `DATABASE_URL`
- **Value**: `${{Postgres.DATABASE_URL}}`
- ⚠️ **Importante**: Use exatamente `${{Postgres.DATABASE_URL}}` (Railway preencherá automaticamente)

#### Variável 2: SECRET_KEY
- **Name**: `SECRET_KEY`
- **Value**: Gere uma chave segura:
  ```bash
  python -c "import secrets; print(secrets.token_hex(32))"
  ```
  Ou use: `sua-chave-super-secreta-mude-isso-em-producao-123456789`

#### Variável 3: FLASK_APP
- **Name**: `FLASK_APP`
- **Value**: `run.py`

#### Variável 4: FLASK_ENV
- **Name**: `FLASK_ENV`
- **Value**: `production`

### Passo 3.5: Configurar Build e Start

1. No serviço da aplicação, vá em **"Settings"**
2. Verifique:
   - **Build Command**: (deixe vazio - Railway detecta automaticamente)
   - **Start Command**: `gunicorn run:app` (já está no Procfile)

### Passo 3.6: Gerar Domínio Público

1. No serviço da aplicação, vá em **"Settings"**
2. Role até **"Networking"**
3. Clique em **"Generate Domain"**
4. O Railway gerará uma URL como: `seu-projeto-production.up.railway.app`

---

## 🗄️ PARTE 4: Configurar Banco de Dados

### Passo 4.1: Instalar Railway CLI (Opcional mas Recomendado)

```bash
# No Mac/Linux
npm i -g @railway/cli

# Ou via Homebrew (Mac)
brew install railway

# No Windows
npm i -g @railway/cli
```

### Passo 4.2: Login no Railway CLI

```bash
railway login
```

Isso abrirá o navegador para autenticação.

### Passo 4.3: Linkar ao Projeto

```bash
cd /Users/apple/Documents/Code2025/emprestimo_python
railway link
```

Selecione o projeto que você criou.

---

## 🔧 PARTE 5: Executar Migrações

### Passo 5.1: Executar Migrações via CLI

```bash
railway run flask db upgrade
```

### Passo 5.2: Inicializar Dados Básicos

```bash
railway run python init_db.py
```

Isso criará:
- Perfis (Administrador, Usuário)
- Usuário admin padrão (email: `admin@example.com`, senha: `admin123`)
- Filiação padrão

### Passo 5.3: Alternativa: Via Terminal Web do Railway

1. No dashboard do Railway, clique no serviço da aplicação
2. Vá em **"Deployments"**
3. Clique nos **"..."** do último deploy
4. Selecione **"View Logs"** ou **"Open Shell"**
5. Execute os comandos manualmente

---

## ✅ PARTE 6: Verificar Deploy

### Passo 6.1: Testar Health Check

Acesse: `https://seu-projeto-production.up.railway.app/healthz`

Deve retornar: `{"status": "ok"}`

### Passo 6.2: Acessar Aplicação

1. Acesse a URL gerada pelo Railway
2. Você verá a tela de login

### Passo 6.3: Primeiro Login

**Credenciais padrão:**
- **Email**: `admin@example.com`
- **Senha**: `admin123`

⚠️ **IMPORTANTE**: Altere a senha imediatamente após o primeiro login!

### Passo 6.4: Verificar Logs

1. No Railway, vá em **"Deployments"**
2. Clique no último deploy
3. Veja os logs para verificar se há erros

---

## 🔄 Atualizações Futuras

Sempre que fizer alterações no código:

```bash
# 1. Adicionar mudanças
git add .

# 2. Fazer commit
git commit -m "Descrição das alterações"

# 3. Enviar para GitHub
git push origin main
```

O Railway detecta automaticamente o push e faz o redeploy! 🚀

---

## 🐛 Solução de Problemas

### Problema: "Application failed to respond"

**Solução**: 
1. Verifique os logs no Railway
2. Confirme que o `Procfile` existe e está correto
3. Verifique se `gunicorn` está no `requirements.txt`

### Problema: "Database connection failed"

**Solução**:
1. Verifique se a variável `DATABASE_URL` está configurada
2. Use exatamente: `${{Postgres.DATABASE_URL}}`
3. Confirme que o serviço PostgreSQL está rodando

### Problema: "Module not found"

**Solução**:
1. Verifique se todas as dependências estão no `requirements.txt`
2. Veja os logs do build no Railway
3. Confirme que o build foi bem-sucedido

### Problema: "Port already in use"

**Solução**: O Railway gerencia a porta automaticamente. Não defina `PORT` manualmente.

### Problema: Migrações não executadas

**Solução**:
```bash
railway run flask db init
railway run flask db migrate -m "Initial migration"
railway run flask db upgrade
```

---

## 📊 Monitoramento

### Ver Logs em Tempo Real

1. No Railway, vá em **"Deployments"**
2. Clique no deploy ativo
3. Veja os logs em tempo real

### Métricas (Free Tier)

- ✅ 500 horas de uso por mês
- ✅ $5 de crédito grátis
- ✅ Logs ilimitados
- ✅ Deploy automático

**Limitações**:
- Aplicação "dorme" após 5 minutos de inatividade
- Primeira requisição após dormir pode ser lenta (~30s)
- 512MB RAM
- 1GB storage

---

## 🔐 Checklist de Segurança

Após o deploy, certifique-se de:

- [ ] Alterar `SECRET_KEY` para um valor seguro
- [ ] Alterar senha do admin após primeiro login
- [ ] Verificar que `.env` não está no Git (já está no .gitignore)
- [ ] Revisar permissões de acesso
- [ ] Configurar domínio customizado (opcional)

---

## 📝 Arquivos Criados para Deploy

Os seguintes arquivos foram criados para facilitar o deploy:

- ✅ `Procfile` - Define como iniciar a aplicação
- ✅ `runtime.txt` - Especifica versão do Python
- ✅ `railway.json` - Configurações do Railway
- ✅ `.railwayignore` - Arquivos a ignorar no deploy
- ✅ `requirements.txt` - Atualizado com `gunicorn`

---

## 🎉 Pronto!

Seu sistema está no ar! Acesse a URL fornecida pelo Railway e comece a usar.

**Próximos passos**:
1. ✅ Executar migrações
2. ✅ Inicializar dados básicos
3. ✅ Fazer login e alterar senha
4. ✅ Começar a usar o sistema!

---

## 📞 Suporte

- **Railway Docs**: https://docs.railway.app
- **Railway Discord**: https://discord.gg/railway
- **GitHub Issues**: Abra uma issue no seu repositório

---

**Boa sorte com o deploy! 🚀**
