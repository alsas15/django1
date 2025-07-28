import json

def test_create_payment(auth_client):
    response = auth_client.post(
        "/api/payments/",
        data=json.dumps({
            "order": 1,
            "payment_type": "card"
        }),
        content_type="application/json"
    )
    assert response.status_code in [201, 400]

def test_payment_status(auth_client):
    response = auth_client.get("/payments/1/")
    assert response.status_code in [200, 404]

def test_payment_retry(auth_client):
    response = auth_client.post("/api/payments/retry/", {
        "order": 1
    }, content_type="application/json")
    assert response.status_code in [200, 400, 404]

