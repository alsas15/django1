from math import ceil

from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView


class CategoriesView(APIView):
    def get(self, request):
        categories = [
            {"id": 1, "name": "Смартфоны", "parent": None},
            {"id": 2, "name": "Ноутбуки", "parent": None},
            {"id": 3, "name": "Аксессуары", "parent": None},
            {"id": 4, "name": "Наушники", "parent": 3},
        ]
        return Response(categories)


class CatalogView(APIView):
    def get(self, request: Request):
        filter_name = request.query_params.get("filter[name]")
        min_price = request.query_params.get("filter[minPrice]")
        max_price = request.query_params.get("filter[maxPrice]")
        free_delivery = request.query_params.get("filter[freeDelivery]")
        available = request.query_params.get("filter[available]")

        current_page = int(request.query_params.get("currentPage", 1))
        limit = int(request.query_params.get("limit", 20))

        mock_products = [
            {
                "id": 1,
                "name": "iPhone 15",
                "price": 999,
                "rating": 4.8,
                "reviews": 150,
                "available": True,
                "freeDelivery": True,
            },
            {
                "id": 2,
                "name": "MacBook Pro",
                "price": 1999,
                "rating": 4.9,
                "reviews": 240,
                "available": True,
                "freeDelivery": False,
            },
            {
                "id": 3,
                "name": "Наушники AirPods",
                "price": 199,
                "rating": 4.6,
                "reviews": 320,
                "available": False,
                "freeDelivery": True,
            },
        ]

        filtered = mock_products
        if filter_name:
            filtered = [p for p in filtered if filter_name.lower() in p["name"].lower()]
        if min_price:
            filtered = [p for p in filtered if p["price"] >= float(min_price)]
        if max_price:
            filtered = [p for p in filtered if p["price"] <= float(max_price)]
        if free_delivery is not None:
            if free_delivery.lower() == "true":
                filtered = [p for p in filtered if p["freeDelivery"] is True]
        if available is not None:
            if available.lower() == "true":
                filtered = [p for p in filtered if p["available"] is True]

        total = len(filtered)
        last_page = (total + limit - 1) // limit
        start = (current_page - 1) * limit
        end = start + limit
        paginated = filtered[start:end]

        return Response(
            {"items": paginated, "currentPage": current_page, "lastPage": last_page}
        )


MOCK_PRODUCTS = [
    {
        "id": 1,
        "title": "iPhone 15",
        "price": 999,
        "rating": 4.8,
        "reviews_count": 150,
        "popular": True,
        "limited": False,
        "sale": True,
        "images": [
            {"src": "/media/iphone15.jpg", "alt": "iPhone 15"}
        ]
    },
    {
        "id": 2,
        "title": "MacBook Pro",
        "price": 1999,
        "rating": 4.9,
        "reviews_count": 240,
        "popular": True,
        "limited": True,
        "sale": True,
        "images": [
            {"src": "/media/macbook.jpg", "alt": "MacBook Pro"}
        ]
    },
    {
        "id": 3,
        "title": "AirPods",
        "price": 199,
        "rating": 4.6,
        "reviews_count": 320,
        "popular": False,
        "limited": True,
        "sale": False,
        "images": [
            {"src": "/media/airpods.jpg", "alt": "AirPods"}
        ]
    },
    {
        "id": 4,
        "title": "Apple Watch",
        "price": 399,
        "rating": 4.7,
        "reviews_count": 180,
        "popular": True,
        "limited": False,
        "sale": True,
        "images": [
            {"src": "/media/watch.jpg", "alt": "Apple Watch"}
        ]
    },
]



class PopularProductsView(APIView):
    def get(self, request):
        popular = [p for p in MOCK_PRODUCTS if p.get("popular")]
        return Response(popular)


class LimitedProductsView(APIView):
    def get(self, request):
        limited = [p for p in MOCK_PRODUCTS if p.get("limited")]
        return Response(limited)


class SalesView(APIView):
    def get(self, request: Request):
        page = int(request.query_params.get("currentPage", 1))
        page_size = 2

        sale_items = [p for p in MOCK_PRODUCTS if p.get("sale") is True]
        total = len(sale_items)
        last_page = ceil(total / page_size)
        start = (page - 1) * page_size
        end = start + page_size

        return Response(
            {
                "items": sale_items[start:end],
                "currentPage": page,
                "lastPage": last_page,
            }
        )


class BannersView(APIView):
    def get(self, request):
        banners = [
            {
                "id": 101,
                "name": "Весенняя распродажа",
                "image": "/media/banner1.jpg",
                "price": None,
            },
            {
                "id": 102,
                "name": "Новинки мая",
                "image": "/media/banner2.jpg",
                "price": None,
            },
            {
                "id": 103,
                "name": "Только до конца недели!",
                "image": "/media/banner3.jpg",
                "price": None,
            },
        ]
        return Response(banners)


class ProductDetailView(APIView):
    def get(self, request, id):
        MOCK_PRODUCTS = [
            {
                "id": 1,
                "name": "iPhone 15",
                "price": 999,
                "description": "Флагман от Apple",
                "images": ["/media/iphone15-front.jpg", "/media/iphone15-back.jpg"],
                "rating": 4.8,
                "reviews": [],
                "tags": ["new", "popular"],
                "freeDelivery": True,
                "available": True,
            },
            {
                "id": 2,
                "name": "MacBook Pro",
                "price": 1999,
                "description": "Мощный ноутбук Apple",
                "images": ["/media/macbook-front.jpg"],
                "rating": 4.9,
                "reviews": [],
                "tags": ["bestseller"],
                "freeDelivery": False,
                "available": True,
            },
        ]

        product = next((p for p in MOCK_PRODUCTS if p["id"] == id), None)
        if not product:
            return Response({"error": "Product not found"}, status=404)

        return Response(product)


class ProductReviewView(APIView):
    reviews = {}

    def post(self, request, id):
        data = request.data
        required_fields = {"author", "email", "text", "rate"}

        if not required_fields.issubset(data):
            return Response({"error": "Missing required fields"}, status=400)

        review = {
            "author": data["author"],
            "email": data["email"],
            "text": data["text"],
            "rate": data["rate"],
        }

        if id not in self.reviews:
            self.reviews[id] = []

        self.reviews[id].append(review)

        return Response(self.reviews[id])


class ProductListView(APIView):
    def get(self, request):
        return Response(MOCK_PRODUCTS)
