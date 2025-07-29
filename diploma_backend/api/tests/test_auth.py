import pytest


def test_register(api_client):
    response = api_client.post(
        "/api/auth/register/?name=New+User&username=newuser&password=StrongPass123"
    )
    assert response.status_code == 200
    assert response.data["message"] == "User newuser registered successfully"


def test_login_success(api_client):
    response = api_client.post("/api/auth/login/?username=admin&password=admin")
    assert response.status_code == 200
    assert response.data["message"] == "Login successful"


def test_login_invalid(api_client):
    response = api_client.post("/api/auth/login/?username=admin&password=wrong")
    assert response.status_code == 500
    assert response.data["error"] == "Invalid username or password"


def test_login_missing_fields(api_client):
    response = api_client.post("/api/auth/login/?username=admin")
    assert response.status_code == 500
    assert response.data["error"] == "Missing credentials"


def test_register_missing_fields(api_client):
    response = api_client.post("/api/auth/register/?username=testuser")
    assert response.status_code == 500
    assert response.data["error"] == "Missing fields"


def test_logout(auth_client):
    response = auth_client.post("/api/auth/logout/")
    assert response.status_code == 200
    assert response.data["message"] == "Logged out successfully"
