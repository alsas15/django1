from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from api.serializers.tags import TagSerializer

TAGS = [
    {"id": 1, "name": "Новинка", "category": 1},
    {"id": 2, "name": "Скидка", "category": 2},
    {"id": 3, "name": "Хит", "category": 1},
    {"id": 4, "name": "Для дома", "category": 3},
]


class TagsListView(APIView):
    def get(self, request):
        category_id = request.query_params.get("category")

        if category_id is not None:
            try:
                category_id = int(category_id)
                filtered_tags = [tag for tag in TAGS if tag["category"] == category_id]
            except ValueError:
                return Response(
                    {"error": "Invalid category ID"}, status=status.HTTP_400_BAD_REQUEST
                )
        else:
            filtered_tags = TAGS

        serializer = TagSerializer(filtered_tags, many=True)
        return Response(serializer.data)
