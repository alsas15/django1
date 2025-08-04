from rest_framework import serializers

from .models import SaleItem


class SaleItemSerializer(serializers.ModelSerializer):
    images = serializers.SerializerMethodField()
    title = serializers.CharField(source="product.title")
    price = serializers.FloatField(source="product.price")
    id = serializers.IntegerField(source="product.id")

    class Meta:
        model = SaleItem
        fields = ["id", "title", "price", "salePrice", "dateFrom", "dateTo", "images"]

    def get_images(self, obj):
        return ImageSerializer(obj.product.images.all(), many=True).data
