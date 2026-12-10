import pytest
from fastapi.testclient import TestClient

from main import app, employees


@pytest.fixture(autouse=True)
def clear_store():
    employees.clear()
    yield
    employees.clear()


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def employee_payload():
    return {
        "name": "Alice Smith",
        "email": "alice@example.com",
        "department": "Engineering",
        "salary": 95000,
    }


def test_create_employee(client, employee_payload):
    response = client.post("/employees", json=employee_payload)
    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["name"] == "Alice Smith"
    assert data["email"] == "alice@example.com"
    assert data["department"] == "Engineering"
    assert data["salary"] == 95000


def test_create_employee_invalid_email(client, employee_payload):
    employee_payload["email"] = "not-an-email"
    response = client.post("/employees", json=employee_payload)
    assert response.status_code == 422


def test_create_employee_negative_salary(client, employee_payload):
    employee_payload["salary"] = -1
    response = client.post("/employees", json=employee_payload)
    assert response.status_code == 422


def test_create_employee_missing_field(client):
    response = client.post("/employees", json={"name": "Bob"})
    assert response.status_code == 422


def test_get_employee(client, employee_payload):
    created = client.post("/employees", json=employee_payload).json()
    response = client.get(f"/employees/{created['id']}")
    assert response.status_code == 200
    assert response.json() == created


def test_get_employee_not_found(client):
    response = client.get("/employees/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Employee not found"


def test_list_employees(client, employee_payload):
    client.post("/employees", json=employee_payload)
    client.post("/employees", json={**employee_payload, "email": "bob@example.com"})
    response = client.get("/employees")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_update_employee(client, employee_payload):
    created = client.post("/employees", json=employee_payload).json()
    response = client.put(
        f"/employees/{created['id']}",
        json={"department": "Product", "salary": 110000},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["department"] == "Product"
    assert data["salary"] == 110000
    assert data["name"] == "Alice Smith"
    assert data["email"] == "alice@example.com"


def test_update_employee_not_found(client):
    response = client.put("/employees/999", json={"name": "Bob"})
    assert response.status_code == 404


def test_update_employee_invalid(client, employee_payload):
    created = client.post("/employees", json=employee_payload).json()
    response = client.put(f"/employees/{created['id']}", json={"salary": -5})
    assert response.status_code == 422


def test_delete_employee(client, employee_payload):
    created = client.post("/employees", json=employee_payload).json()
    response = client.delete(f"/employees/{created['id']}")
    assert response.status_code == 204
    assert client.get(f"/employees/{created['id']}").status_code == 404


def test_delete_employee_not_found(client):
    response = client.delete("/employees/999")
    assert response.status_code == 404


def test_openapi_docs_generated(client):
    assert client.get("/openapi.json").status_code == 200
    assert client.get("/docs").status_code == 200
