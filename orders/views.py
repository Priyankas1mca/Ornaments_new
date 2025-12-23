from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q
from .models import Order, OrderCancellation
from .serializers import OrderSerializer, OrderDetailSerializer

class AdminOrderListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        status_filter = request.GET.get('status')
        search = request.GET.get('search')

        orders = Order.objects.all().order_by('-created_at')

        if status_filter:
            orders = orders.filter(status=status_filter)

        if search:
            orders = orders.filter(
                Q(user__username__icontains=search) |
                Q(id__icontains=search)
            )

        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data)
    

class AdminOrderDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, order_id):
        order = Order.objects.get(id=order_id)
        serializer = OrderDetailSerializer(order)
        return Response(serializer.data)

class AdminCancelRequestAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, order_id):
        action = request.data.get("action")  # approve / reject
        cancellation = OrderCancellation.objects.get(order_id=order_id)
        order = cancellation.order

        if action == "approve":
            cancellation.approved = True
            order.status = "Cancelled"
        elif action == "reject":
            cancellation.approved = False
            order.status = "Confirmed"

        cancellation.save()
        order.save()

        return Response({"message": f"Cancellation {action}d"})


class AdminUpdateOrderStatusAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, order_id):
        status_value = request.data.get("status")
        order = Order.objects.get(id=order_id)
        order.status = status_value
        order.save()
        return Response({"message": "Order status updated"})
