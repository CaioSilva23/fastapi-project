#!/bin/bash
# Script para iniciar o servidor de desenvolvimento com Uvicorn

source venv/bin/activate
uvicorn mac.main:app --reload --host 0.0.0.0 --port 8080

