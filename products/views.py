from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Product
from .serializers import ProductSerializer



# Create your views here.

class ProductListView(APIView):
    def get(self,request):
        products = Product.objects.filter(is_available=True)
        serializer=ProductSerializer(products,many=True)
        return Response(serializer.data)


