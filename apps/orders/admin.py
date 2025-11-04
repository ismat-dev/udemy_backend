from django.contrib import admin
from .models import OrderItem,Cart, Order

@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display=['course', 'price']

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display=['owner',  'get_related_items', 'total_price']
    def get_related_items(self, obj):
        return ", ".join([item.course.name for item in obj.items.all()])
    get_related_items.short_description = "Items"

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display=['owner', 'get_related_items', 'total_amount']
    def get_related_items(self, obj):
        return ", ".join([item.course.name for item in obj.items.all()])
    get_related_items.short_description = "Items"