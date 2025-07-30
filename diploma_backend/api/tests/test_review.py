def test_product_reviews_list(api_client):
    response = api_client.get("/api/reviews/?product_id=1")
    assert response.status_code == 200


def test_add_review(auth_client):
    response = auth_client.post(
        "/api/reviews/",
        {
            "product_id": 1,
            "author": "Test User",
            "email": "test@example.com",
            "text": "Good product!",
            "rate": 4,
        },
        format="json",
    )
    assert response.status_code in [201, 200]
