from rest_framework import serializers
from .models import Cart


class CartSerializer(serializers.ModelSerializer):
    product_name= serializers.CharField(source="product.name",read_only=True)
    product_price= serializers.DecimalField(source="product.price", max_digits=8,decimal_places=2,read_only=True)


    class Meta:
        model=Cart
        fields=['id','product','product_name','product_price','quantity']