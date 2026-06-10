"""
Test Module 1: Authentication & Authorization
Tests registration, login, JWT, RBAC.
"""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import Base, get_db

# ── Test Database (SQLite in-memory for tests) ────────────────────────────────
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base.metadata.create_all(bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


# ── Test Data ─────────────────────────────────────────────────────────────────
TEST_STUDENT = {
    "full_name": "Test Student",
    "email": "student@test.com",
    "password": "Test@1234",
    "confirm_password": "Test@1234",
    "role": "student",
}

TEST_TEACHER = {
    "full_name": "Test Teacher",
    "email": "teacher@test.com",
    "password": "Test@1234",
    "confirm_password": "Test@1234",
    "role": "teacher",
}


# ── Test Cases ─────────────────────────────────────────────────────────────────

class TestRegistration:
    def test_register_student_success(self):
        response = client.post("/api/auth/register", json=TEST_STUDENT)
        assert response.status_code == 201
        data = response.json()
        assert data["email"] == TEST_STUDENT["email"]
        assert data["role"] == "student"
        assert "hashed_password" not in data

    def test_register_duplicate_email(self):
        client.post("/api/auth/register", json=TEST_STUDENT)
        response = client.post("/api/auth/register", json=TEST_STUDENT)
        assert response.status_code == 409

    def test_register_weak_password(self):
        data = {**TEST_STUDENT, "email": "weak@test.com", "password": "weak", "confirm_password": "weak"}
        response = client.post("/api/auth/register", json=data)
        assert response.status_code == 422

    def test_register_password_mismatch(self):
        data = {**TEST_STUDENT, "email": "mismatch@test.com", "confirm_password": "Different@1234"}
        response = client.post("/api/auth/register", json=data)
        assert response.status_code == 422

    def test_register_invalid_email(self):
        data = {**TEST_STUDENT, "email": "not-an-email", "confirm_password": TEST_STUDENT["password"]}
        response = client.post("/api/auth/register", json=data)
        assert response.status_code == 422


class TestLogin:
    def setup_method(self):
        client.post("/api/auth/register", json=TEST_STUDENT)

    def test_login_success(self):
        response = client.post("/api/auth/login", json={
            "email": TEST_STUDENT["email"],
            "password": TEST_STUDENT["password"],
        })
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert "refresh_token" in data
        assert data["token_type"] == "bearer"
        assert data["role"] == "student"

    def test_login_wrong_password(self):
        response = client.post("/api/auth/login", json={
            "email": TEST_STUDENT["email"],
            "password": "WrongPassword@123",
        })
        assert response.status_code == 401

    def test_login_unknown_email(self):
        response = client.post("/api/auth/login", json={
            "email": "nobody@test.com",
            "password": "Test@1234",
        })
        assert response.status_code == 401


class TestAuthenticatedEndpoints:
    def setup_method(self):
        client.post("/api/auth/register", json=TEST_STUDENT)
        login_res = client.post("/api/auth/login", json={
            "email": TEST_STUDENT["email"],
            "password": TEST_STUDENT["password"],
        })
        self.token = login_res.json()["access_token"]
        self.headers = {"Authorization": f"Bearer {self.token}"}

    def test_get_me(self):
        response = client.get("/api/auth/me", headers=self.headers)
        assert response.status_code == 200
        data = response.json()
        assert data["email"] == TEST_STUDENT["email"]

    def test_access_without_token(self):
        response = client.get("/api/auth/me")
        assert response.status_code == 401

    def test_student_cannot_access_admin(self):
        response = client.get("/api/admin/dashboard/stats", headers=self.headers)
        assert response.status_code == 403

    def test_student_cannot_access_teacher(self):
        response = client.get("/api/teacher/exams", headers=self.headers)
        assert response.status_code == 403


class TestHealthCheck:
    def test_health_endpoint(self):
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
