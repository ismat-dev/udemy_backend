from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.RegisterView.as_view()),
    path('login/', views.LoginView.as_view()),
    path('exit/', views.LogOutView.as_view()),

    # for roles
    path('update_admin/<int:pk>/', views.UpdateOwnAccountAdmin.as_view()),
    path('update_seller/<int:pk>/', views.UpdateOwnAccountSeller.as_view()),
    path('update_buyer/<int:pk>/', views.UpdateOwnAccountBuyer.as_view()),

    # for forgot password

    path("reset_password/", views.PasswordResetRequestView.as_view()), 
    path("reset_password_confirm/", views.PasswordResetConfirmView.as_view()), 

    path('users/', views.UserListApiView.as_view())
]
