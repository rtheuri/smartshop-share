from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Product, CartItem, Order

# Homepage — shows introduction and links to sections
def home(request):
    return render(request, 'orders/home.html')  # Home template for orders app

# Products page — list all available items
def products(request):
    items = Product.objects.all()
    return render(request, 'orders/products.html', {'products': items})

# Cart page — show user's shopping cart
@login_required
def cart(request):
    cart_items = CartItem.objects.all()  # Replace with user's cart if needed
    return render(request, 'cart/cart.html', {'cart_items': cart_items})

# Checkout page
@login_required
def checkout(request):
    return render(request, 'cart/checkout.html')

# Orders page — show user's previous orders
@login_required
def orders(request):
    sample_orders = Order.objects.all()  # Replace with user's orders if needed
    return render(request, 'orders/orders.html', {'orders': sample_orders})
