from django.db import models


class Tag(models.Model):
    name = models.CharField(max_length=100)


class Product(models.Model):
    category = models.IntegerField()
    title = models.CharField(max_length=255)
    price = models.FloatField()
    count = models.IntegerField()
    date = models.CharField(max_length=255)
    description = models.TextField()
    full_description = models.TextField(blank=True, null=True)
    free_delivery = models.BooleanField(default=False)
    tags = models.ManyToManyField(Tag, blank=True)
    rating = models.FloatField(default=0)
    reviews_count = models.IntegerField(default=0)


class Image(models.Model):
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="images"
    )
    src = models.CharField(max_length=255)
    alt = models.CharField(max_length=255)


class SaleItem(models.Model):
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="sale_items"
    )
    sale_price = models.FloatField()
    date_from = models.CharField(max_length=100)
    date_to = models.CharField(max_length=100)


class Specification(models.Model):
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="specifications"
    )
    name = models.CharField(max_length=255)
    value = models.CharField(max_length=255)


class Review(models.Model):
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="reviews"
    )
    author = models.CharField(max_length=255)
    email = models.EmailField()
    text = models.TextField()
    rate = models.IntegerField()
    date = models.CharField(max_length=100)


class Order(models.Model):
    full_name = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    delivery_type = models.CharField(max_length=50)
    payment_type = models.CharField(max_length=50)
    total_cost = models.FloatField()
    status = models.CharField(max_length=50)
    city = models.CharField(max_length=100)
    address = models.CharField(max_length=255)
    created_at = models.CharField(max_length=100)


class OrderProduct(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="products")
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    count = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)


class Category(models.Model):
    name = models.CharField(max_length=255, unique=True, verbose_name="Название категории")
    slug = models.SlugField(max_length=255, unique=True, verbose_name="URL идентификатор")
    description = models.TextField(blank=True, verbose_name="Описание категории")
    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        related_name='children',
        blank=True,
        null=True,
        verbose_name="Родительская категория"
    )
    is_active = models.BooleanField(default=True, verbose_name="Активна")

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
        ordering = ['name']

    def __str__(self):
        return self.name