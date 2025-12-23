from django.urls import path
from .views import AdminLoginAPIView

urlpatterns = [
    path("admin/login/", AdminLoginAPIView.as_view()),
]
