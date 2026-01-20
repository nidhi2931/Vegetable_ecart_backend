from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Order,OrderItem
from cart.models import Cart

# Create your views here.

class OrderView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self,request):
        orders = Order.objects.filter(user=request.user)
        serializer= OrderSerializer(orders,many=True)
        return Response(serializer.data)

    
    def post(self,request):
        cart_items=Cart.objects.filter(user=request.user)

        if not cart_items.exists():
            return Response({"error":"Cart is empty."},status=400)

        total = 0
        for item in cart_items:
            total += item.product.price * item.quantity

        order = Order.objects.create(
            user = request.user,
            total_price = total
        )
        for item in cart_items:
            OrderItem.objects.create(
                order = order,
                product=item.product,
                quantity = item.quantity,
                price = item.product.price
            )
        cart_items.delete()

        return Response({"message":"Order Placed Successfully."})

