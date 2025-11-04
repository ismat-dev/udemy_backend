from django.shortcuts import render
from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

# local
from .serializers import InVoiceSerializer, PaymentSerializer
from .models import Invoice, Payment
from .permissions import IsUser

class CreateBillingView(generics.CreateAPIView):
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated, IsUser]
    def get_queryset(self):
        return Payment.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        payment = serializer.save(user=self.request.user)
        invoice = payment.invoice

        if payment.amount < invoice.amount:
            payment.status = 'failed'
            payment.save()
            return Response({'error': 'Pul miqdori yetarli emas'}, status=status.HTTP_400_BAD_REQUEST)
        
        payment.status == 'success'
        payment.save()

        invoice.is_paid = True
        invoice.save()

        order = invoice.order
        order.is_paid = True
        order.status = 'paid'
        order.save()
        return Response({'detail': 'Succesfully paid'}, status=status.HTTP_201_CREATED)
        
class InVoiceCreateApiView(generics.CreateAPIView):
    serializer_class = InVoiceSerializer
    permission_classes = [IsAuthenticated, IsUser]

    def get_queryset(self):
        return Invoice.objects.filter(user=self.request.user)
    
