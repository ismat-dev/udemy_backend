from django.db import models
from django.core.validators import FileExtensionValidator
from apps.core.models import BaseModel
class Category(BaseModel):
    title = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)
    def __str__(self):
        return self.title
    
class Course(BaseModel):
    category = models.ForeignKey('catalog.Category', on_delete=models.CASCADE, related_name='category_course')
    name = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    video_url = models.URLField(max_length=200)

    def __str__(self):
        return self.name


