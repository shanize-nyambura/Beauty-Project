from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('booking/', views.booking, name='booking'),
    path("register/", views.register_view, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path('community-care/', views.community_care, name='community_care'),
    path('community-thanks/', views.community_thanks, name='community_thanks'),
    path('payments/', views.make_payment, name='payments'),
    
]

# payment sector...
path(
    'payment/',
    views.make_payment,
    name='payment'
),

path(
    'api/mpesa/callback/',
    views.mpesa_callback,
    name='mpesa_callback'
),

urlpatterns += [
    path("donate/", views.donate_view, name="donate"),
]