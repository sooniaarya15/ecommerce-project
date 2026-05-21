from django.shortcuts import render, redirect
from .models import OrderItem, Order
from .forms import OrderCreateForm
from cart.cart import Cart
from shop.models import Product  # Stock update ke liye Product model zaroori hai

from django.contrib.auth.decorators import login_required

@login_required
def order_create(request):
    cart = Cart(request)
    if request.method == 'POST':
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            # Agar user login hai toh use order se connect karein
            if request.user.is_authenticated:
                order.user = request.user
            order.save()

            for item in cart:
                product = item['product']
                quantity = item['quantity']

                # 1. Order ke items ko database mein save karein
                OrderItem.objects.create(
                    order=order,
                    product=product,
                    price=item['price'],
                    quantity=quantity
                )

                # 2. STOCK KAM KARNE KA LOGIC
                # Product ka purana stock nikaal kar usme se quantity ghatayein
                product.stock -= quantity
                product.save()

            # Order banne ke baad cart khali karein
            cart.clear()
            
            # Success page par redirect karein
            return render(request, 'orders/created.html', {'order': order})
    else:
        form = OrderCreateForm()
    
    return render(request, 'orders/order_create.html', {'cart': cart, 'form': form})

def user_orders(request):
    """User ki order history dikhane ke liye"""
    if request.user.is_authenticated:
        # Latest orders sabse upar dikhane ke liye order_by("-id")
        orders = Order.objects.filter(user=request.user).order_by("-id")
    else:
        orders = []
        
    return render(request, 'orders/user_orders.html', {'orders': orders})