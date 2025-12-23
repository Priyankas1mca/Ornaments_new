from django.urls import path
from .views import AdminOrderListAPIView, AdminOrderDetailAPIView, AdminCancelRequestAPIView, AdminUpdateOrderStatusAPIView

urlpatterns = [
    path("admin/orders/", AdminOrderListAPIView.as_view()),
    path("admin/orders/<int:order_id>/", AdminOrderDetailAPIView.as_view()),
    path("admin/orders/<int:order_id>/cancel-action/", AdminCancelRequestAPIView.as_view()),
    path("admin/orders/<int:order_id>/status/", AdminUpdateOrderStatusAPIView.as_view()),


]
