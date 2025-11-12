# 🚗 API de Carros - FastAPI

API RESTful moderna para gerenciamento de carros, construída com FastAPI seguindo as melhores práticas.

## 📋 Características

- ✅ FastAPI com documentação automática (Swagger/ReDoc)
- ✅ SQLAlchemy 2.0 com SQLite
- ✅ Pydantic v2 para validação de dados
- ✅ Arquitetura limpa em camadas
- ✅ Logging estruturado com Loguru
- ✅ Configuração via variáveis de ambiente
- ✅ CORS configurável
- ✅ Type hints completos

## 🏗️ Estrutura do Projeto

```
mac/
├── api/
│   └── v1/
│       ├── router.py              # Router principal da API v1
│       └── endpoints/
│           └── cars.py            # Endpoints de carros
├── core/
│   ├── config.py                  # Configurações centralizadas
│   ├── deps.py                    # Dependências compartilhadas
│   └── logging.py                 # Configuração de logging
├── db/
│   ├── session.py                 # Sessão e engine do SQLAlchemy
│   ├── base.py                    # Importa todos os modelos
│   ├── models/
│   │   └── car.py                 # Modelo Car
│   └── repositories/
│       └── car_repository.py      # Operações de BD para Car
├── schemas/
│   └── car_schema.py              # Schemas Pydantic
└── main.py                        # Ponto de entrada da aplicação
```

## 🚀 Instalação e Execução

### 1. Criar ambiente virtual

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

### 2. Instalar dependências

```bash
pip install -r requirements.txt
```

### 3. Configurar variáveis de ambiente (opcional)

```bash
cp .env.example .env
# Edite o arquivo .env conforme necessário
```

### 4. Inicializar banco de dados

```bash
python init_db.py
```

### 5. Executar a aplicação

```bash
uvicorn mac.main:app --reload --host 0.0.0.0 --port 8080
```

## 📚 Documentação da API

Após iniciar o servidor, acesse:

- **Swagger UI**: http://localhost:8080/docs
- **ReDoc**: http://localhost:8080/redoc
- **OpenAPI JSON**: http://localhost:8080/openapi.json

## 🛣️ Endpoints Disponíveis

### Carros

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/api/v1/cars/` | Listar todos os carros |
| GET | `/api/v1/cars/{id}` | Obter carro por ID |
| POST | `/api/v1/cars/` | Criar novo carro |
| PUT | `/api/v1/cars/{id}` | Atualizar carro |
| DELETE | `/api/v1/cars/{id}` | Deletar carro |

### Health Check

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/` | Status da API |
| GET | `/health` | Health check |

## 📝 Exemplo de Requisição

### Criar um carro

```bash
curl -X POST "http://localhost:8080/api/v1/cars/" \
  -H "Content-Type: application/json" \
  -d '{
    "brand": "Toyota",
    "model": "Corolla",
    "year": 2024,
    "price": 120000.00
  }'
```

### Listar todos os carros

```bash
curl -X GET "http://localhost:8080/api/v1/cars/"
```

## 🔧 Configurações

As configurações podem ser feitas via arquivo `.env` ou variáveis de ambiente:

| Variável | Descrição | Padrão |
|----------|-----------|--------|
| `APP_NAME` | Nome da aplicação | `API de Carros` |
| `DATABASE_URL` | URL do banco de dados | `sqlite:///./foo.db` |
| `LOG_LEVEL` | Nível de log | `INFO` |
| `FASTAPI_HOST` | Host do servidor | `0.0.0.0` |
| `FASTAPI_PORT` | Porta do servidor | `8080` |

## 📦 Dependências Principais

- **FastAPI**: Framework web moderno
- **Uvicorn**: Servidor ASGI
- **SQLAlchemy**: ORM para banco de dados
- **Pydantic**: Validação de dados
- **Loguru**: Sistema de logging

## 🏛️ Arquitetura

O projeto segue uma arquitetura em camadas:

1. **API Layer** (`api/`): Endpoints e routers
2. **Core Layer** (`core/`): Configurações e dependências centrais
3. **Business Layer** (`services/`): Lógica de negócio (opcional)
4. **Data Layer** (`db/`): Modelos e repositórios
5. **Schema Layer** (`schemas/`): Validação e serialização

## 🧪 Testando a API

Você pode testar a API usando:

1. **Swagger UI** (recomendado): http://localhost:8080/docs
2. **cURL** (ver exemplos acima)
3. **Postman** ou **Insomnia**
4. **Python requests**

```python
import requests

response = requests.get("http://localhost:8080/api/v1/cars/")
print(response.json())
```

## 📄 Licença

Este projeto é de código aberto para fins educacionais.

---

**Desenvolvido com ❤️ usando FastAPI**
