from django.shortcuts import render

from .models import Product


def home(request):
    products = Product.objects.all()

    for product in products:
        product.value_total = product.price * product.quantity

    return render(request, 'index.html', context={
        'products': products
    })
