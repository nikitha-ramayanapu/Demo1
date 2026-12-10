# Employee Management API

A REST API for managing employees, built with FastAPI and Pydantic.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
uvicorn main:app --reload
```

Interactive API documentation (Swagger UI) is auto-generated at
`http://127.0.0.1:8000/docs`, and the OpenAPI schema at
`http://127.0.0.1:8000/openapi.json`.

## Endpoints

| Method | Path                  | Description                 |
| ------ | --------------------- | --------------------------- |
| POST   | `/employees`          | Add an employee             |
| GET    | `/employees`          | List all employees          |
| GET    | `/employees/{id}`     | Retrieve employee details   |
| PUT    | `/employees/{id}`     | Update employee information |
| DELETE | `/employees/{id}`     | Delete an employee          |

## Tests

```bash
pytest
```
