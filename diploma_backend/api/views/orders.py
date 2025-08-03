import random

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

orders_data = {}


class OrdersView(APIView):
    def get(self, request):
        user_id = 1
        orders = orders_data.get(user_id, [])
        return Response(orders)

    def post(self, request):
        user_id = 1
        basket = request.data

        if not isinstance(basket, list):
            return Response(
                {"error": "Basket must be a list"}, status=status.HTTP_400_BAD_REQUEST
            )

        if not basket:
            return Response(
                {"error": "Basket is empty"}, status=status.HTTP_400_BAD_REQUEST
            )

        order_id = random.randint(1000, 9999)
        new_order = {"orderId": order_id, "items": basket}

        orders = orders_data.setdefault(user_id, [])
        orders.append(new_order)

        return Response({"orderId": order_id})


class OrderDetailView(APIView):
    def get(self, request, id):
        user_id = 1
        orders = orders_data.get(user_id, [])
        for order in orders:
            if order["orderId"] == id:
                return Response(order)
        return Response({"error": "Order not found"}, status=404)

    def post(self, request, id):
        user_id = 1
        orders = orders_data.get(user_id, [])
        for order in orders:
            if order["orderId"] == id:
                order["confirmed"] = True
                return Response({"message": "Order confirmed"})
        return Response({"error": "Order not found"}, status=404)
