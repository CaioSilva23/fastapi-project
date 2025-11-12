#!/bin/bash
# Script para iniciar o servidor de produção com Gunicorn

source venv/bin/activate
gunicorn mac.main:app \
    --workers 4 \
    --worker-class uvicorn.workers.UvicornWorker \
    --bind 0.0.0.0:8080 \
    --access-logfile - \
    --error-logfile -
