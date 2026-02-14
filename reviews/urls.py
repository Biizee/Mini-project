from django.urls import path
import reviews.views as reviews_v

urlpatterns = [
    path("", reviews_v.products_list, name="product-list"),
    path("/<int:pk>/", reviews_v.product_details, name="product-details"),
]
