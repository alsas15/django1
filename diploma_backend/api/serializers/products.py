from rest_framework import serializers

from .models import Product


class ProductShortSerializer(serializers.ModelSerializer):
    images = ImageSerializer(many=True, required=False)
    tags = TagSerializer(many=True, required=False)

    class Meta:
        model = Product
        fields = [
            "id",
            "category",
            "title",
            "price",
            "count",
            "date",
            "description",
            "freeDelivery",
            "images",
            "tags",
            "reviews_count",
            "rating",
        ]


class ProductFullSerializer(serializers.ModelSerializer):
    images = ImageSerializer(many=True, required=False)
    tags = TagSerializer(many=True, required=False)
    reviews = ReviewSerializer(many=True, required=False)
    specifications = SpecificationSerializer(many=True, required=False)

    class Meta:
        model = Product
        fields = [
            "id",
            "category",
            "title",
            "price",
            "count",
            "date",
            "description",
            "fullDescription",
            "freeDelivery",
            "images",
            "tags",
            "reviews",
            "specifications",
            "rating",
        ]
