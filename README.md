# Daily Diet API

API REST desenvolvida com Flask para controle de refeições diárias.

O projeto permite criar, listar, atualizar, buscar e remover refeições, armazenando as informações em banco de dados SQLite.

Este projeto foi desenvolvido como desafio prático de Flask com foco em:

- organização de código
- arquitetura em camadas
- CRUD completo
- validações
- testes automatizados

---

# Tecnologias utilizadas

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- SQLite
- Pytest
- Pylint

---

# Funcionalidades

- Cadastro de refeições
- Listagem de refeições
- Busca de refeição por ID
- Atualização de refeições
- Remoção de refeições
- Validação de payload
- Tratamento de exceções
- Persistência em banco de dados

---

# Estrutura do projeto

```text
app/
├── database/
│   └── db.py
│
├── models/
│   └── meal_model.py
│
├── routes/
│   └── meals_routes.py
│
├── services/
│   └── meals_service.py
│
├── utils/
│   ├── exceptions.py
│   └── validations.py
│
└── __init__.py

tests/
├── integration/
│   └── test_meals_routes.py
│
├── unit/
│   ├── test_meal_model.py
│   ├── test_meals_service.py
│   └── test_validations.py
│
└── conftest.py

migrations/
instance/
run.py
requirements.txt
```

---

# Instalação

Clone o repositório:

```bash
git clone <URL_DO_REPOSITORIO>
```

Entre na pasta do projeto:

```bash
cd DAILY-DIET-API
```

Crie o ambiente virtual:

```bash
python -m venv venv
```

Ative o ambiente virtual:

## Windows

```bash
venv\Scripts\activate
```

## Linux/Mac

```bash
source venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

---

# Executando o projeto

```bash
python run.py
```

A aplicação estará disponível em:

```text
http://127.0.0.1:5000
```

---

# Executando os testes

```bash
pytest
```

---

# Endpoints

| Método | Endpoint | Descrição |
| :--- | :--- | :--- |
| POST | `/meals` | Criar refeição |
| GET | `/meals` | Listar refeições |
| GET | `/meals/<id>` | Buscar refeição por ID |
| PUT | `/meals/<id>` | Atualizar refeição |
| DELETE | `/meals/<id>` | Remover refeição |

---

# Exemplo de payload

```json
{
  "name": "Pizza",
  "description": "Cheat meal",
  "date_time": "2026-05-24T20:00:00",
  "is_on_diet": false
}
```

---

# Exemplo de resposta

```json
{
  "message": "Meal created successfully",
  "meal": {
    "id": 1,
    "name": "Pizza",
    "description": "Cheat meal",
    "date_time": "2026-05-24T20:00:00",
    "is_on_diet": false,
    "created_at": "2026-05-26T17:03:56.798321"
  }
}
```

---

# Testes

O projeto possui:

- testes unitários
- testes de integração
- validações automatizadas

---

# Autor

Michelle Kurtz