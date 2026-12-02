from django.urls import path
from . import views

from django.contrib.auth import views as auth_views # This imports django's inbuilt login and logout views

app_name='tracker'

urlpatterns = [
    path('login/',auth_views.LoginView.as_view(template_name ='tracker/login.html'),name='login'), #  auth_views.LoginView() turns the built-in class into something path can use.
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', views.register, name='register'),
    path('', views.dashboard, name='dashboard'), # Note there's no .as_view() here, because this is a function, not a class.
    path('applications/<int:pk>/edit/', views.application_update, name='application_update'),
    path('applications/new/', views.application_create, name='application_create'),
    path('applications/<int:pk>/delete/', views.application_delete, name='application_delete'),
]

