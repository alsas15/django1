from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView


class SignInView(APIView):
    def post(self, request):
        username = request.query_params.get("username")
        password = request.query_params.get("password")

        if not username or not password:
            return Response(
                {"error": "Missing credentials"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

        if username == "admin" and password == "admin":
            return Response({"message": "Login successful"}, status=status.HTTP_200_OK)

        return Response(
            {"error": "Invalid username or password"},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )


class SignUpView(APIView):
    def post(self, request):
        name = request.query_params.get("name")
        username = request.query_params.get("username")
        password = request.query_params.get("password")

        if not all([name, username, password]):
            return Response(
                {"error": "Missing fields"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

        return Response(
            {"message": f"User {username} registered successfully"},
            status=status.HTTP_200_OK,
        )


class SignOutView(APIView):
    def post(self, request):
        return Response(
            {"message": "Logged out successfully"}, status=status.HTTP_200_OK
        )
