import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_run_assignment_endpoint(client):
    response = client.post("/algorithm/run")
    assert response.status_code == 200

def test_login_endpoint(client):
    response = client.post("/auth/login", json={"email": "student1@example.com", "password": "1234"})
    assert response.status_code == 200
    assert "access_token" in response.json()

def test_register_endpoint(client):
    response = client.post("/auth/register", json={
        "firstname": "John",
        "lastname": "Doe",
        "email": "john@example.com",
        "password": "1234",
        "role": "student"
    })
    assert response.status_code == 200
    assert "access_token" in response.json()

def test_get_student_by_id_endpoint(client):
    response = client.get("/users/students/1")
    assert response.status_code == 200
    print(response.json())
    assert "user_id" in response.json()
    assert response.json()["user_id"] == 1

def test_get_ta_by_id_endpoint(client):
    response = client.get("/users/prof/2")
    assert response.status_code == 200
    assert response.json()["role"] == "ta"
    assert response.json()["user_id"] == 2

def test_get_all_students_endpoint(client):
    response = client.get("/users/students")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0

def test_student_preferences_endpoint(client):
    response = client.get("/users/student/preferences/1")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_student_person_preferences_endpoint(client):
    response = client.get("/users/student/person-preferences/1")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_student_selected_activities_endpoint(client):
    response = client.get("/users/student/selected-activities/1")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_student_submitted_preferences_endpoint(client):
    response = client.get("/users/student/submitted-preferences")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_students_no_submitted_preferences_endpoint(client):
    response = client.get("/users/student/no-submissions")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

