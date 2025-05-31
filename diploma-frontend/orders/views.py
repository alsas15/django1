from django.shortcuts import render, redirect
from .models import Order, OrderItem
from catalog.models import Product

def create_order(request):
    if request.method == 'POST':
        order = Order.objects.create(user=request.user)
        product = Product.objects.first()
        OrderItem.objects.create(order=order, product=product, quantity=1)
        return redirect('orders:order_detail', pk=order.pk)
    return render(request, 'orders/create_order.html')

def order_detail(request, pk):
    order = Order.objects.get(pk=pk)
    return render(request, 'orders/order_detail.html', {'order': order})
