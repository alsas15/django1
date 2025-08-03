from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .orders import orders_data

PAYMENTS = []


class PaymentCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        data = request.data
        order_id = data.get("order")
        payment_type = data.get("payment_type")

        if not order_id or payment_type not in ("card", "cash"):
            return Response({"error": "Invalid input"}, status=400)

        payment = {
            "id": len(PAYMENTS) + 1,
            "order": order_id,
            "payment_type": payment_type,
            "status": "success",
        }
        PAYMENTS.append(payment)
        return Response(payment, status=201)


class PaymentView(APIView):
    def post(self, request, id):
        user_id = 1
        payment_info = request.data

        orders = orders_data.get(user_id, [])
        for order in orders:
            if order["orderId"] == id:
                order["paid"] = True
                order["payment"] = payment_info
                return Response({"message": "Payment successful"})

        return Response({"error": "Order not found"}, status=status.HTTP_404_NOT_FOUND)
