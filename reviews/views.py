from django.shortcuts import render, redirect
from reviews.models import Review, Product
from django.http import HttpResponse

# Create your views here.

def products_list(request):
    products = Product.objects.all()
    context = {
        "product_list": products
    }
    return render(
        request,
        template_name="reviews/products_list.html",
        context=context
    )