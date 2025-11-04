from django.db import models
from django.conf import settings
from apps.core.models import BaseModel
from apps.orders.models import Order
import uuid

class PaymentMethod(models.TextChoices):
    CARD = "card", "Karta orqali"
    CLICK = "click", "Click"
    PAYME = "payme", "Payme"
    CASH = "cash", "Naqd pul"

class PaymentStatus(models.TextChoices):
    PENDING = "pending", "Kutilmoqda"
    SUCCESS = "success", "To‘landi"
    FAILED = "failed", "Xato"
    CANCELLED = "cancelled", "Bekor qilingan"


class Invoice(BaseModel):
    order = models.OneToOneField(Order, on_delete=models.CASCADE, related_name='invoice')
    invoice_number = models.CharField(max_length=20, unique=True)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    issued_at = models.DateTimeField(auto_now_add=True)
    is_paid = models.BooleanField(default=False)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Invoice #{self.invoice_number} - {self.amount} so'm"

    def mark_as_paid(self):
        self.is_paid = True
        self.save()


class Payment(BaseModel):
    invoice = models.ForeignKey(Invoice, on_delete=models.CASCADE, related_name='payments')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    method = models.CharField(max_length=20, choices=PaymentMethod.choices)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(max_length=20, choices=PaymentStatus.choices, default=PaymentStatus.PENDING)
    transaction_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=True)
    paid_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.amount} so'm ({self.status})"

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if self.status == PaymentStatus.SUCCESS:
            self.invoice.mark_as_paid()
            self.invoice.order.status = "paid"
            self.invoice.order.save()
