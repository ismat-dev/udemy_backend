from django.urls import path

from . import views

urlpatterns = [
    path('create_billing/', views.CreateBillingView.as_view()),
    path('create_invoice/', views.InVoiceCreateApiView.as_view()),

]
