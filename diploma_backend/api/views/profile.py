from django.core.files.storage import default_storage
from rest_framework import status
from rest_framework.parsers import FormParser, MultiPartParser
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from api.serializers.profile import (ChangePasswordSerializer,
                                     UserProfileSerializer)

USER_DATA = {
    1: {"id": 1, "name": "Admin User", "username": "admin"},
}

USER_PASSWORDS = {1: "oldPass123"}


class UserProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user_id = request.user.id
        user = USER_DATA.get(user_id)

        if not user:
            return Response(
                {"error": "User not found"}, status=status.HTTP_404_NOT_FOUND
            )

        return Response(user)

    def post(self, request):
        user_id = 1
        existing_user = USER_DATA.get(user_id, {})
        data = {**existing_user, **request.data}

        serializer = UserProfileSerializer(data=data)

        if serializer.is_valid():
            USER_DATA[user_id] = serializer.validated_data
            return Response(USER_DATA[user_id])

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ChangePasswordView(APIView):
    def post(self, request):
        user_id = 1
        serializer = ChangePasswordSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        current = serializer.validated_data["currentPassword"]
        new = serializer.validated_data["newPassword"]

        if USER_PASSWORDS.get(user_id) != current:
            return Response(
                {"error": "Current password is incorrect"},
                status=status.HTTP_403_FORBIDDEN,
            )

        USER_PASSWORDS[user_id] = new
        return Response({"message": "Password updated successfully"})


class UploadAvatarView(APIView):
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request):
        if "avatar" not in request.FILES:
            return Response(
                {"error": "No avatar uploaded"}, status=status.HTTP_400_BAD_REQUEST
            )

        avatar = request.FILES["avatar"]
        filename = default_storage.save(f"avatars/{avatar.name}", avatar)

        return Response({"message": "Avatar uploaded", "file": filename})
