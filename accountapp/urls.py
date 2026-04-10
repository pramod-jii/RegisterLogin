
from django.urls import path
from . import views


urlpatterns = [
    path('', views.signupPage, name=''),
    path('login/', views.loginPage, name='login'),
    path('logout/', views.logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard')

]
