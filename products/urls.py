from django.urls import path
from .views import ProductListCreateAPIView, ProductDetailAPIView

urlpatterns = [
    path("admin/products/", ProductListCreateAPIView.as_view()),
    path("admin/products/<int:product_id>/", ProductDetailAPIView.as_view()),
]
