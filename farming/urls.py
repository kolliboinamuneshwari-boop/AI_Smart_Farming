from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('robot/', views.robot, name='robot'),
    path('monitoring/', views.monitoring, name='monitoring'),
    path('about/', views.about, name='about'),
    path('crop/', views.crop_recommendation, name='crop_recommendation'),
    path('weather/', views.weather, name='weather'),
    path('fertilizer/', views.fertilizer, name='fertilizer'),
    path('disease/', views.disease_detection, name='disease_detection'),
    path('login/', views.user_login, name='login'),
    path('register/', views.register, name='register'),
    path('logout/', views.user_logout, name='logout'),
]
