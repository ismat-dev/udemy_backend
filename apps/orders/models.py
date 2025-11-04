from django.db import models
from apps.catalog.models import Category, Course
from apps.core.models import BaseModel
from apps.users.models import UserProfile

class OrderItem(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)

    @property
    def total_price(self):
        return self.price * self.quantity

    def __str__(self):
        return f"{self.course.name} x {self.quantity} (Price: {self.price})"


class Order(BaseModel):
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    items = models.ManyToManyField(OrderItem, related_name='orders')
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=50)
    is_paid = models.BooleanField(default=False)

    def __str__(self):
        return f"Order #{self.id} by {self.owner}"

class Cart(BaseModel):
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    items = models.ManyToManyField(OrderItem)

    def __str__(self):
        return f"{self.owner.username} - {self.total_price} so'm"

    @property
    def total_price(self):
        total = []
        for item in self.items.all():
            total.append(item.price * item.quantity)
        return total