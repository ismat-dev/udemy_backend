from django.urls import path
from . import views

urlpatterns = [
    path('listview/', views.CourseListApiView.as_view()),
    path('create_catalog/', views.CourseCreateApiView.as_view()),
    path('update_delete_catalog/<int:pk>/', views.CourseRetrieveUpdateDestroyAPIView.as_view()),

    # category
    path('category_create/', views.CategoryCreateApiView.as_view()),
    path('category/', views.CategoryListApiView.as_view()),
    path('category_update/<int:pk>/', views.CategoryRetrieveUpdateDestroyAPIView.as_view()),
]
