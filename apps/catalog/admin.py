from django.contrib import admin
from .models import Category, Course

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['title', 'description']

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['category', 'name']
