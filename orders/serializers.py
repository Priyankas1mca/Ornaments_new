from rest_framework import serializers
from .models import Order, OrderCancellation

class OrderSerializer(serializers.ModelSerializer):
    customer = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = Order
        fields = [
            'id',
            'customer',
            'created_at',
            'total_amount',
            'status'
        ]


class OrderDetailSerializer(serializers.ModelSerializer):
    customer = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = Order
        fields = '__all__'


class OrderCancellationSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderCancellation
        fields = '__all__'
