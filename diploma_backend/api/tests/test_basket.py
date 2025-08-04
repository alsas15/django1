import json


def test_add_to_basket(auth_client):
    response = auth_client.post(
        "/api/basket/",
        data=json.dumps({"id": 1, "count": 2}),
        content_type="application/json",
    )
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_view_basket(auth_client):
    response = auth_client.get("/api/basket/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
