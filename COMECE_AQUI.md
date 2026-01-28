# 🚀 COMECE AQUI - Deploy no Railway

## 📖 Documentação Disponível

Este projeto contém documentação completa para fazer deploy no Railway:

### 📄 Documentos Principais

1. **[GUIA_COMPLETO_DEPLOY.md](GUIA_COMPLETO_DEPLOY.md)** ⭐
   - **LEIA ESTE PRIMEIRO!**
   - Guia passo a passo completo e detalhado
   - Todas as instruções necessárias

2. **[SETUP_GIT.md](SETUP_GIT.md)**
   - Como inicializar Git
   - Como criar repositório no GitHub
   - Comandos Git essenciais

3. **[RESUMO_DEPLOY.md](RESUMO_DEPLOY.md)**
   - Resumo rápido dos comandos
   - Checklist de deploy

---

## ⚡ Início Rápido (5 minutos)

### Passo 1: Inicializar Git

```bash
cd /Users/apple/Documents/Code2025/emprestimo_python

# Opção A: Usar script automático
./INICIALIZAR_GIT.sh SEU_USUARIO_GITHUB

# Opção B: Manual
git init
git add .
git commit -m "Initial commit"
```

### Passo 2: Criar Repositório no GitHub

1. Acesse: https://github.com/new
2. Nome: `emprestimo-python`
3. **NÃO marque** opções de inicialização
4. Clique em "Create repository"

### Passo 3: Conectar ao GitHub

```bash
git remote add origin https://github.com/SEU_USUARIO/emprestimo-python.git
git branch -M main
git push -u origin main
```

### Passo 4: Deploy no Railway

1. Acesse: https://railway.app
2. Login com GitHub
3. "New Project" → "Deploy from GitHub repo"
4. Selecione `emprestimo-python`
5. Adicione PostgreSQL: "+ New" → "Database" → "Add PostgreSQL"

### Passo 5: Configurar Variáveis

No serviço da aplicação → "Variables":

```
DATABASE_URL=${{Postgres.DATABASE_URL}}
SECRET_KEY=sua-chave-secreta-aqui
FLASK_APP=run.py
FLASK_ENV=production
```

### Passo 6: Executar Migrações

```bash
railway login
railway link
railway run flask db upgrade
railway run python init_db.py
```

### Passo 7: Acessar

1. No Railway: "Settings" → "Generate Domain"
2. Acesse a URL gerada
3. Login: `admin@example.com` / `admin123`
4. **Altere a senha imediatamente!**

---

## 📚 Para Mais Detalhes

Consulte **[GUIA_COMPLETO_DEPLOY.md](GUIA_COMPLETO_DEPLOY.md)** para instruções detalhadas de cada passo.

---

## 🆘 Precisa de Ajuda?

- **Railway Docs**: https://docs.railway.app
- **GitHub Docs**: https://docs.github.com
- **Logs do Railway**: Veja em "Deployments" → Clique no deploy

---

**Boa sorte! 🎉**
