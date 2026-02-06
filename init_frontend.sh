#!/usr/bin/env bash

set -e

echo "🚀 Initialisation du frontend Next.js (Kaoz)"

# Vérifier qu'on est à la racine du projet
if [ ! -d "apps" ]; then
  echo "❌ Dossier apps introuvable. Lance ce script à la racine du projet."
  exit 1
fi

# Vérifier Node.js
if ! command -v node &> /dev/null; then
  echo "❌ Node.js n'est pas installé."
  exit 1
fi

# Aller dans apps/web
mkdir -p apps/web
cd apps/web

# Si package.json existe déjà, on n'écrase pas
if [ -f "package.json" ]; then
  echo "ℹ️ Frontend déjà initialisé (package.json existant)"
  echo "👉 Tu peux lancer : npm run dev"
  exit 0
fi

echo "📦 Création de l'application Next.js"

# Création Next.js (non interactive)
npx create-next-app@latest . \
  --app \
  --ts \
  --eslint \
  --tailwind \
  --src-dir \
  --import-alias "@/*" \
  --use-npm

echo ""
echo "✅ Frontend Next.js initialisé avec succès"
echo ""
echo "Pour lancer le frontend :"
echo "cd apps/web"
echo "npm run dev"
echo ""
echo "URL : http://localhost:3000"
