from django.contrib import admin

from .models import (Image, Order, OrderProduct, Product, Review, SaleItem,
                     Specification, Tag)


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "price", "free_delivery")
    search_fields = ("title",)
    list_filter = ("free_delivery",)


@admin.register(Image)
class ImageAdmin(admin.ModelAdmin):
    list_display = ("id", "src", "alt")


@admin.register(SaleItem)
class SaleItemAdmin(admin.ModelAdmin):
    list_display = ("id", "product", "sale_price", "date_from", "date_to")


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("id", "product", "author", "rate", "date")
    list_filter = ("rate",)


@admin.register(Specification)
class SpecificationAdmin(admin.ModelAdmin):
    list_display = ("id", "product", "name", "value")


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "full_name", "created_at", "status")
    list_filter = ("status",)


@admin.register(OrderProduct)
class OrderProductAdmin(admin.ModelAdmin):
    list_display = ("id", "order", "product", "count")
