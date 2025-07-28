import pytest


def test_get_profile(auth_client):
    response = auth_client.get("/api/profile/")
    assert response.status_code == 200
    assert response.data["username"] == "admin"
    assert response.data["name"] == "Admin User"
    assert isinstance(response.data["id"], int)


def test_update_profile(auth_client):
    new_data = {
        "id": 1,
        "name": "New Name",
        "username": "newusername"
    }
    response = auth_client.post("/api/profile/", new_data, format="json")
    assert response.status_code == 200
    assert response.data["name"] == "New Name"
    assert response.data["username"] == "newusername"
    assert isinstance(response.data["id"], int)


def test_change_password_success(auth_client, django_user_model):
    user = django_user_model.objects.get(username="testuser")
    user.set_password("oldPass123")
    user.save()

    payload = {
        "currentPassword": "oldPass123",
        "newPassword": "newPass456"
    }
    response = auth_client.post("/api/profile/change-password/", payload, format="json")
    assert response.status_code == 200
    assert response.data["message"] == "Password updated successfully"


def test_change_password_wrong_current(auth_client):
    payload = {
        "currentPassword": "wrongpass",
        "newPassword": "newPass456"
    }
    response = auth_client.post("/api/profile/change-password/", payload, format="json")
    assert response.status_code == 403
    assert response.data["error"] == "Current password is incorrect"


def test_change_password_invalid(auth_client):
    response = auth_client.post("/api/profile/change-password/", {}, format="json")
    assert response.status_code == 400
    assert "currentPassword" in response.data
    assert "newPassword" in response.data


def test_upload_avatar(auth_client, tmp_path):
    file_path = tmp_path / "avatar.png"
    file_path.write_bytes(b"test image content")

    with file_path.open("rb") as f:
        response = auth_client.post(
            "/api/profile/upload-avatar/",
            {"avatar": f},
            format="multipart"
        )
        assert response.status_code == 200
        assert "file" in response.data


@pytest.mark.parametrize("field,value", [
    ("name", "Name Updated"),
    ("username", "updatedusername"),
])
def test_partial_profile_update(auth_client, field, value):
    response = auth_client.post("/api/profile/", {field: value}, format="json")
    assert response.status_code == 200
    assert response.data[field] == value

def test_unauthorized_access(api_client):
    response = api_client.get("/api/profile/")
    assert response.status_code == 403 or response.status_code == 401
