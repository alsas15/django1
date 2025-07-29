import pytest


def test_product_list(api_client):
    response = api_client.get("/api/products/")
    assert response.status_code == 200


def test_product_detail(api_client):
    response = api_client.get("/catalog/product/1")
    assert response.status_code in [200, 404]


def test_product_list_filters(api_client):
    response = api_client.get("/api/products/?price_min=1000&price_max=5000")
    assert response.status_code == 200


def test_product_list_sorting(api_client):
    response = api_client.get("/api/products/?sort=price_desc")
    assert response.status_code == 200


def test_product_list_pagination(api_client):
    response = api_client.get("/api/products/?page=1&page_size=10")
    assert response.status_code == 200


@pytest.mark.parametrize("product_id", [1, 9999])
def test_product_detail_variants(api_client, product_id):
    response = api_client.get(f"/catalog/product/{product_id}")
    assert response.status_code in [200, 404]
