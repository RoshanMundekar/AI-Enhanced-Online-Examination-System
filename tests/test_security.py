"""
Test Module 8: Security
Tests password hashing, JWT, CSRF protection.
"""

import pytest
from app.utils.security import (
    hash_password, verify_password,
    create_access_token, create_refresh_token,
    decode_token, generate_csrf_token, calculate_grade
)
from datetime import timedelta


class TestPasswordHashing:
    def test_hash_is_different_from_plain(self):
        plain = "MyPassword@123"
        hashed = hash_password(plain)
        assert hashed != plain

    def test_verify_correct_password(self):
        plain = "MyPassword@123"
        hashed = hash_password(plain)
        assert verify_password(plain, hashed) is True

    def test_verify_wrong_password(self):
        plain = "MyPassword@123"
        hashed = hash_password(plain)
        assert verify_password("WrongPassword@123", hashed) is False

    def test_two_hashes_differ(self):
        plain = "SamePassword@123"
        hash1 = hash_password(plain)
        hash2 = hash_password(plain)
        assert hash1 != hash2  # bcrypt salt makes each hash unique


class TestJWT:
    def test_create_and_decode_access_token(self):
        data = {"sub": "42", "role": "student", "email": "test@test.com"}
        token = create_access_token(data)
        payload = decode_token(token)
        assert payload is not None
        assert payload["sub"] == "42"
        assert payload["role"] == "student"
        assert payload["type"] == "access"

    def test_expired_token_returns_none(self):
        data = {"sub": "1", "role": "student", "email": "t@t.com"}
        token = create_access_token(data, expires_delta=timedelta(seconds=-1))
        result = decode_token(token)
        assert result is None

    def test_tampered_token_returns_none(self):
        token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.TAMPERED.signature"
        result = decode_token(token)
        assert result is None

    def test_refresh_token_type(self):
        data = {"sub": "1", "role": "student", "email": "t@t.com"}
        token = create_refresh_token(data)
        payload = decode_token(token)
        assert payload["type"] == "refresh"


class TestCSRF:
    def test_csrf_token_is_non_empty(self):
        token = generate_csrf_token()
        assert len(token) > 20

    def test_two_csrf_tokens_differ(self):
        t1 = generate_csrf_token()
        t2 = generate_csrf_token()
        assert t1 != t2


class TestGrading:
    def test_grade_a_plus(self):
        assert calculate_grade(95.0) == "A+"

    def test_grade_a(self):
        assert calculate_grade(85.0) == "A"

    def test_grade_b_plus(self):
        assert calculate_grade(75.0) == "B+"

    def test_grade_b(self):
        assert calculate_grade(65.0) == "B"

    def test_grade_c(self):
        assert calculate_grade(55.0) == "C"

    def test_grade_d(self):
        assert calculate_grade(45.0) == "D"

    def test_grade_f(self):
        assert calculate_grade(30.0) == "F"

    def test_grade_boundary_pass(self):
        assert calculate_grade(40.0) == "D"

    def test_grade_boundary_fail(self):
        assert calculate_grade(39.9) == "F"
