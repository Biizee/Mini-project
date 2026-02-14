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

def product_details(request, pk):
    product = Product.objects.get(id = pk)
    reviews = Review.objects.all()
    context = {
        "product": product,
        "reviews": reviews,
    }

    if request.method == "POST":
            product_id = request.POST.get("product-id")
            author = request.POST.get("author")
            text = request.POST.get("text")
            rating = request.POST.get("rating")

            try:
                pr = Product.objects.get(id = product_id)

            except ValueError:
                return HttpResponse(
                    "Wrong values!",
                    status=400
                )

            except Product.DoesNotExist:
                return HttpResponse(
                    "This product doesn't exist",
                    status=400
                )

            review = Review.objects.create(
                product=pr,
                author=author,
                text=text,
                rating=rating,
            )

            return redirect("product-details", pk=product.id)

    else:
        return render(
            request,
            template_name="reviews/product_details.html",
            context=context,
        )