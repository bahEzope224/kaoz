#!/usr/bin/env bash

set -e

echo "🚀 Initialisation du backend FastAPI (Kaoz)"

# Aller dans le dossier API
if [ ! -d "apps/api" ]; then
  echo "❌ Dossier apps/api introuvable. Lance ce script à la racine du projet."
  exit 1
fi

cd apps/api

# Vérifier Python
if ! command -v python3 &> /dev/null; then
  echo "❌ Python3 n'est pas installé."
  exit 1
fi

# Création du virtualenv
if [ ! -d ".venv" ]; then
  echo "🐍 Création du virtualenv"
  python3 -m venv .venv
else
  echo "ℹ️ Virtualenv déjà existant"
fi

# Activation du venv
source .venv/bin/activate

# Mise à jour pip
echo "⬆️ Mise à jour de pip"
pip install --upgrade pip

# Installation des dépendances
if [ -f "requirements.txt" ]; then
  echo "📦 Installation des dépendances"
  pip install -r requirements.txt
else
  echo "❌ requirements.txt introuvable"
  exit 1
fi

echo ""
echo "✅ Backend FastAPI initialisé avec succès"
echo ""
echo "Pour lancer l'API :"
echo "cd apps/api"
echo "source .venv/bin/activate"
echo "uvicorn main:app --reload --port 8000"
