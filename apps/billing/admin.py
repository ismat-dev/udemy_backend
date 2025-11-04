from django.contrib import admin
from .models import Invoice, Payment

@admin.register(Invoice)
class IsVoiceAdmin(admin.ModelAdmin):
    list_display=['order', 'invoice_number', 'amount']

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display=['invoice', 'user', 'method']