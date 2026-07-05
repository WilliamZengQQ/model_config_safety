#!/usr/bin/env bash
set -euo pipefail

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$PROJECT_DIR"

if ! command -v poetry >/dev/null 2>&1; then
  echo "Poetry is not installed or not available in PATH."
  echo "Please install Poetry first: https://python-poetry.org/docs/#installation"
  exit 1
fi

if [ ! -f ".env" ]; then
  if [ -f ".env.example" ]; then
    cp .env.example .env
    echo "Created .env from .env.example."
  else
    echo ".env.example not found. Please create .env manually."
    exit 1
  fi
fi

OLLAMA_MODEL_NAME="llama3.1"
if [ -f ".env" ]; then
  ENV_MODEL="$(grep -E "^OLLAMA_MODEL=" .env | tail -n 1 | cut -d "=" -f 2- | tr -d '"')"
  if [ -n "$ENV_MODEL" ]; then
    OLLAMA_MODEL_NAME="$ENV_MODEL"
  fi
fi

if ! command -v ollama >/dev/null 2>&1; then
  echo "Ollama is not installed or not available in PATH."
  echo "Please install Ollama first: https://ollama.com/download"
  exit 1
fi

if ! ollama list >/dev/null 2>&1; then
  echo "Ollama is not responding."
  echo "Please start Ollama first:"
  echo
  echo "  ollama serve"
  echo
  exit 1
fi

if ! ollama list | awk 'NR > 1 {print $1}' | grep -Eqx "$OLLAMA_MODEL_NAME(:.*)?"; then
  echo "Ollama model '$OLLAMA_MODEL_NAME' is not available locally."
  echo "Please download it first:"
  echo
  echo "  ollama pull $OLLAMA_MODEL_NAME"
  echo
  exit 1
fi

poetry run python main.py
