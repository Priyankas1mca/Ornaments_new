from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Sum
from orders.models import Order
from products.models import Product

class AdminDashboardAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        total_orders = Order.objects.count()
        total_products = Product.objects.count()
        pending_orders = Order.objects.filter(status='Pending').count()
        completed_orders = Order.objects.filter(status='Completed').count()

        recent_orders = Order.objects.order_by('-created_at')[:5]
        recent_orders_data = [
            {
                "order_id": o.id,
                "status": o.status,
                "amount": o.total_amount,
                "date": o.created_at.date()
            }
            for o in recent_orders
        ]

        revenue = Order.objects.filter(
            status='Completed'
        ).aggregate(total=Sum('total_amount'))['total'] or 0

        return Response({
            "cards": {
                "total_orders": total_orders,
                "total_products": total_products,
                "pending_orders": pending_orders,
                "completed_orders": completed_orders
            },
            "sales_overview": {
                "total_revenue": revenue
            },
            "recent_orders": recent_orders_data
        })
