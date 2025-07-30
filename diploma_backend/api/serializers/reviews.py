from rest_framework import serializers


class ReviewSerializer(serializers.Serializer):
    author = serializers.CharField()
    email = serializers.EmailField()
    text = serializers.CharField()
    rate = serializers.IntegerField(min_value=1, max_value=5)
