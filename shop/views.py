from django.shortcuts import render, get_object_or_404
from .models import Category, Product

def product_list(request):
    products = Product.objects.all()
    query = request.GET.get('search') # URL se 'search' parameter uthayega
    if query:
        products = products.filter(name__icontains=query) # Naam mein search karega
    return render(request, 'shop/product/list.html', {'products': products})

def product_detail(request, id, slug):
    product = get_object_or_404(Product, id=id, slug=slug)
    return render(request, 'shop/product/detail.html', {'product': product})

