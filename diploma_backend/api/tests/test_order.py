import json

def test_create_order(auth_client):
    basket = [{"id": 1, "count": 2}]
    response = auth_client.post(
        "/api/orders/",
        data=json.dumps(basket),
        content_type="application/json"
    )
    assert response.status_code == 200
    data = response.json()
    assert "orderId" in data

def test_order_list(auth_client):
    response = auth_client.get("/api/orders/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_order_detail(auth_client):
    response = auth_client.get("/api/orders/1/")
    assert response.status_code in [200, 404]

def test_create_order_empty_basket(auth_client):
    response = auth_client.post(
        "/api/orders/",
        data="[]",
        content_type="application/json"
    )
    assert response.status_code == 400
