#!/bin/bash

# Script para inicializar Git e conectar ao GitHub
# Uso: ./INICIALIZAR_GIT.sh SEU_USUARIO_GITHUB

if [ -z "$1" ]; then
    echo "❌ Erro: Forneça seu nome de usuário do GitHub"
    echo "Uso: ./INICIALIZAR_GIT.sh seu-usuario-github"
    exit 1
fi

GITHUB_USER=$1
REPO_NAME="emprestimo-python"

echo "🚀 Inicializando Git..."
git init

echo "📦 Adicionando arquivos..."
git add .

echo "💾 Fazendo commit inicial..."
git commit -m "Initial commit: Sistema de Empréstimos Python/PostgreSQL"

echo "🔗 Adicionando remote do GitHub..."
git remote add origin https://github.com/$GITHUB_USER/$REPO_NAME.git 2>/dev/null || {
    echo "⚠️  Remote já existe. Removendo e recriando..."
    git remote remove origin
    git remote add origin https://github.com/$GITHUB_USER/$REPO_NAME.git
}

echo "🌿 Renomeando branch para main..."
git branch -M main

echo ""
echo "✅ Git inicializado com sucesso!"
echo ""
echo "📝 PRÓXIMOS PASSOS:"
echo "1. Crie o repositório no GitHub: https://github.com/new"
echo "   Nome: $REPO_NAME"
echo "   NÃO marque 'Initialize with README'"
echo ""
echo "2. Depois execute:"
echo "   git push -u origin main"
echo ""
echo "3. Se pedir autenticação, use um Personal Access Token"
echo "   (não sua senha do GitHub)"
echo ""
