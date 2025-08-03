from rest_framework.response import Response
from rest_framework.views import APIView

basket_data = {}


class BasketView(APIView):
    def get(self, request):
        user_id = 1  # request.user.id
        basket = basket_data.get(user_id, [])
        return Response(basket)

    def post(self, request):
        user_id = 1
        item_id = request.data.get("id")
        count = request.data.get("count", 1)

        if item_id is None:
            return Response({"error": "Missing item id"}, status=400)

        basket = basket_data.setdefault(user_id, [])

        for item in basket:
            if item["id"] == item_id:
                item["count"] += count
                break
        else:
            basket.append({"id": item_id, "count": count})

        return Response(basket)

    def delete(self, request):
        user_id = 1
        item_id = request.data.get("id")
        count = request.data.get("count", 1)

        if item_id is None:
            return Response({"error": "Missing item id"}, status=400)

        basket = basket_data.get(user_id, [])

        for item in basket:
            if item["id"] == item_id:
                item["count"] -= count
                if item["count"] <= 0:
                    basket.remove(item)
                break

        return Response(basket)
