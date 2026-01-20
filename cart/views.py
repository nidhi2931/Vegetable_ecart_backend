from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import Cart
from .serializers import CartSerializer

class CartView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self,request):
        cart_items=Cart.objects.filter(user=request.user)
        serializer = CartSerializer(cart_items,many=True)
        return Response(serializer.data)

    def post(self,request):
        product_id = request.data.get('product')
        quantity= request.data.get('quantity',1)

        cart_items,created = Cart.objects.get_or_create(user=request.user,
        product_id = product_id
        )

        if not created:
            cart_item.quantity += int(quantity)
        
        cart_item.save()

        return Response({"message":"Item added to cart"})


    def delete(self,request):
        cart_id = request.data.get('cart_id')
        Cart.objects.filter(id=cart_id,user = request.user).delete()
        return Response({"message":"Item removed from cart."})

    def put(self,request):
        cart_id = request.data.get('cart_id')
        quantity = request.data.get('quantity')


        cart_item = Cart.objects.get(id=cart_id,user=request.user)
        cart_item.quantity=quantity
        cart_item.save()

        return Response({"message":"Quantity updated"})
