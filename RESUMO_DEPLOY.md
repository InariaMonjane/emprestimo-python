# 📋 Resumo Rápido: Deploy no Railway

## ⚡ Comandos Rápidos

### 1. Inicializar Git

```bash
cd /Users/apple/Documents/Code2025/emprestimo_python
./INICIALIZAR_GIT.sh SEU_USUARIO_GITHUB
```

Ou manualmente:

```bash
git init
git add .
git commit -m "Initial commit: Sistema de Empréstimos"
```

### 2. Criar Repositório no GitHub

1. Acesse: https://github.com/new
2. Nome: `emprestimo-python`
3. **NÃO marque** nenhuma opção de inicialização
4. Clique em "Create repository"

### 3. Conectar ao GitHub

```bash
git remote add origin https://github.com/SEU_USUARIO/emprestimo-python.git
git branch -M main
git push -u origin main
```

### 4. Deploy no Railway

1. Acesse: https://railway.app
2. Login com GitHub
3. "New Project" → "Deploy from GitHub repo"
4. Selecione `emprestimo-python`
5. Adicione PostgreSQL: "+ New" → "Database" → "Add PostgreSQL"

### 5. Variáveis de Ambiente no Railway

No serviço da aplicação → "Variables":

```
DATABASE_URL=${{Postgres.DATABASE_URL}}
SECRET_KEY=sua-chave-secreta-aqui
FLASK_APP=run.py
FLASK_ENV=production
```

### 6. Executar Migrações

```bash
railway login
railway link
railway run flask db upgrade
railway run python init_db.py
```

### 7. Gerar Domínio

No serviço → "Settings" → "Generate Domain"

---

## 📚 Documentação Completa

- **[GUIA_COMPLETO_DEPLOY.md](GUIA_COMPLETO_DEPLOY.md)** - Guia detalhado passo a passo
- **[DEPLOY_RAILWAY.md](DEPLOY_RAILWAY.md)** - Guia técnico de deploy
- **[SETUP_GIT.md](SETUP_GIT.md)** - Como configurar Git

---

## ✅ Checklist Final

- [ ] Git inicializado
- [ ] Repositório criado no GitHub
- [ ] Código enviado para GitHub
- [ ] Projeto criado no Railway
- [ ] PostgreSQL adicionado
- [ ] Variáveis de ambiente configuradas
- [ ] Migrações executadas
- [ ] Dados iniciais criados
- [ ] Domínio gerado
- [ ] Aplicação acessível
- [ ] Login funcionando
- [ ] Senha do admin alterada

---

**Pronto para deploy! 🚀**
