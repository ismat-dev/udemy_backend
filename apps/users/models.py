from django.db import models
from django.contrib.auth.models import AbstractUser

class UserProfile(AbstractUser):
    ROLE_STATUS = [
        ('MENTOR', 'MENTOR'),
        ('CUSTOMER', 'CUSTOMER'),
        ('ADMIN', 'ADMIN'),
    ]


    email = models.EmailField(max_length=254, unique=True)
    username = models.CharField(max_length=50, unique=True)
    role = models.CharField(max_length=50, choices=ROLE_STATUS, default="ADMIN")
    image = models.ImageField(upload_to='images/')

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ['username']
    
    def __str__(self):
        return f"{self.username} ({self.role})"