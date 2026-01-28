# 📦 Guia Rápido: Inicializar Git e Criar Repositório

## 🚀 Passo a Passo Completo

### 1️⃣ Inicializar Git no Projeto

Abra o terminal e navegue até a pasta do projeto:

```bash
cd /Users/apple/Documents/Code2025/emprestimo_python
```

Inicialize o repositório Git:

```bash
git init
```

### 2️⃣ Verificar Status

Veja quais arquivos serão adicionados:

```bash
git status
```

### 3️⃣ Adicionar Arquivos ao Git

Adicione todos os arquivos (exceto os que estão no .gitignore):

```bash
git add .
```

### 4️⃣ Fazer o Primeiro Commit

```bash
git commit -m "Initial commit: Sistema de Empréstimos Python/PostgreSQL"
```

### 5️⃣ Criar Repositório no GitHub

1. Acesse [github.com](https://github.com) e faça login
2. Clique no **"+"** no canto superior direito
3. Selecione **"New repository"**
4. Preencha:
   - **Repository name**: `emprestimo-python`
   - **Description**: "Sistema de Empréstimos desenvolvido em Python/Flask com PostgreSQL"
   - **Visibility**: Escolha **Public** ou **Private**
   - ⚠️ **NÃO marque** "Add a README file" (já temos)
   - ⚠️ **NÃO marque** "Add .gitignore" (já temos)
   - ⚠️ **NÃO marque** "Choose a license" (opcional)
5. Clique em **"Create repository"**

### 6️⃣ Conectar Repositório Local ao GitHub

Após criar o repositório, o GitHub mostrará comandos. Execute no terminal:

**Substitua `SEU_USUARIO` pelo seu nome de usuário do GitHub:**

```bash
git remote add origin https://github.com/SEU_USUARIO/emprestimo-python.git
git branch -M main
git push -u origin main
```

### 7️⃣ Autenticação no GitHub

Se pedir autenticação:

**Opção A: Personal Access Token (Recomendado)**

1. Vá em: GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Clique em **"Generate new token (classic)"**
3. Dê um nome: `Railway Deploy`
4. Selecione escopo: **`repo`** (todas as permissões)
5. Clique em **"Generate token"**
6. **COPIE O TOKEN** (você não verá novamente!)
7. Use o token como senha quando o Git pedir

**Opção B: GitHub CLI**

```bash
# Instalar GitHub CLI (se não tiver)
brew install gh

# Login
gh auth login

# Depois pode fazer push normalmente
git push -u origin main
```

### 8️⃣ Verificar se Funcionou

Acesse seu repositório no GitHub:
```
https://github.com/SEU_USUARIO/emprestimo-python
```

Você deve ver todos os arquivos do projeto!

---

## 🔄 Comandos para Futuras Atualizações

Sempre que fizer alterações:

```bash
# Ver o que mudou
git status

# Adicionar arquivos modificados
git add .

# Fazer commit
git commit -m "Descrição do que foi alterado"

# Enviar para GitHub
git push origin main
```

---

## 📝 Exemplo de Commits

```bash
git commit -m "Adicionar funcionalidade de despesas"
git commit -m "Corrigir bug no cálculo de prestações"
git commit -m "Melhorar interface do dashboard"
git commit -m "Adicionar validações no formulário de cliente"
```

---

## ⚠️ Arquivos que NÃO vão para o Git

O arquivo `.gitignore` já está configurado para ignorar:
- Arquivos Python compilados (`__pycache__/`)
- Ambiente virtual (`venv/`, `env/`)
- Arquivo `.env` (variáveis de ambiente)
- Banco de dados local (`.db`, `.sqlite`)
- Logs (`.log`)

---

## ✅ Checklist Final

- [ ] Git inicializado (`git init`)
- [ ] Arquivos adicionados (`git add .`)
- [ ] Primeiro commit feito (`git commit`)
- [ ] Repositório criado no GitHub
- [ ] Remote adicionado (`git remote add origin`)
- [ ] Código enviado para GitHub (`git push`)
- [ ] Repositório visível no GitHub

---

## 🆘 Problemas Comuns

### Erro: "remote origin already exists"

```bash
git remote remove origin
git remote add origin https://github.com/SEU_USUARIO/emprestimo-python.git
```

### Erro: "failed to push some refs"

```bash
git pull origin main --allow-unrelated-histories
git push -u origin main
```

### Esqueceu o nome de usuário do GitHub?

Acesse: https://github.com/settings/profile

---

**Pronto! Seu código está no GitHub! 🎉**

Agora siga o guia `DEPLOY_RAILWAY.md` para fazer o deploy!
