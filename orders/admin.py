from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Order, OrderCancellation

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "total_amount", "status", "created_at")
    list_filter = ("status",)
    search_fields = ("id", "user__username")


@admin.register(OrderCancellation)
class OrderCancellationAdmin(admin.ModelAdmin):
    list_display = ("order", "approved", "requested_at")
    list_filter = ("approved",)
