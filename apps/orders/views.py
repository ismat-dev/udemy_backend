from django.shortcuts import render
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

# local
from .serializers import OrderItemSerializer, CartSerializer
from .models import OrderItem, Cart
from .permissions import IsUser
from apps.core.paginations import CustomPageNumberPagination
from .service import checkout_cart
from apps.core.exceptions import ValueErrorCheck

class OrderItemCreateApiView(generics.CreateAPIView):
    serializer_class = OrderItemSerializer
    permission_classes = [IsAuthenticated, IsUser]

    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        price = serializer.validated_data.get('price')
        course = serializer.validated_data.get('course')
        quantity = serializer.validated_data.get('quantity')

        cart,_ = Cart.objects.get_or_create(owner=self.request.user)
        if _:
            cart.total_amount = 0
            cart.save()
        order_item = OrderItem.objects.create(
            course=course,
            price=price,
            quantity=quantity
        )

        cart.items.add(order_item)
        
        total = price * quantity
        return Response({'detail': serializer.data, 'sum': total, 'card': cart.id}, status=status.HTTP_200_OK)

class CartListApiView(generics.ListAPIView):
    serializer_class = CartSerializer
    permission_classes = [IsAuthenticated, IsUser]
    pagination_class = CustomPageNumberPagination

    def get_queryset(self):
        return Cart.objects.filter(owner=self.request.user)
    
# checkout view
class CheckoutView(APIView):
    def post(self, request):
        user = request.user
        try:
            order = checkout_cart(user)
            return Response({'order_id': order.id, 'total_amount': order.total_amount}, status=status.HTTP_200_OK)
        except:
            raise ValueErrorCheck()
        