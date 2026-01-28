#!/bin/bash

# Script para facilitar o deploy
# Uso: ./scripts/deploy.sh "Mensagem do commit"

if [ -z "$1" ]; then
    echo "❌ Erro: Forneça uma mensagem de commit"
    echo "Uso: ./scripts/deploy.sh 'Sua mensagem aqui'"
    exit 1
fi

echo "🔄 Adicionando arquivos..."
git add .

echo "💾 Fazendo commit..."
git commit -m "$1"

echo "📤 Enviando para GitHub..."
git push origin main

echo "✅ Deploy iniciado! O Railway detectará automaticamente o push."
echo "📊 Acompanhe o progresso em: https://railway.app"
