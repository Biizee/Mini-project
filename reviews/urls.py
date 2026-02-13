from django.urls import path
import reviews.views as reviews_v

urlpatterns = [
    path("", reviews_v.products_list, name="product-list"),
]