from django.urls import path
from . import views

urlpatterns = [
    path('create_order/', views.OrderItemCreateApiView.as_view()),
    path('cart/', views.CartListApiView.as_view()),
    path('check/', views.CheckoutView.as_view())

]
