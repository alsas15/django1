from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from api.serializers.reviews import ReviewSerializer


class ProductReviewView(APIView):
    """
    Работа с отзывом для конкретного продукта по id из URL.
    Например, POST /product/1/review
    """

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
        return Response(review, status=201)


class ProductReviewsView(APIView):
    """
    Работа с отзывами через query параметр product_id.
    GET /reviews/?product_id=1 — получить отзывы
    POST /reviews/ с product_id в теле — добавить отзыв
    """

    reviews = {}

    def get(self, request):
        product_id = request.query_params.get("product_id")
        if not product_id:
            return Response({"error": "Missing product_id"}, status=400)

        try:
            product_id = int(product_id)
        except ValueError:
            return Response({"error": "Invalid product_id"}, status=400)

        return Response(self.reviews.get(product_id, []))

    def post(self, request):
        data = request.data
        required_fields = {"author", "email", "text", "rate", "product_id"}

        if not required_fields.issubset(data):
            return Response({"error": "Missing required fields"}, status=400)

        try:
            product_id = int(data["product_id"])
        except (ValueError, TypeError):
            return Response({"error": "Invalid product_id"}, status=400)

        review = {
            "author": data["author"],
            "email": data["email"],
            "text": data["text"],
            "rate": data["rate"],
        }

        if product_id not in self.reviews:
            self.reviews[product_id] = []

        self.reviews[product_id].append(review)
        return Response(review, status=201)
