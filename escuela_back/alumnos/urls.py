from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('alumnos/', views.lista_alumnos, name='lista_alumnos'),
    path('login/', auth_views.LoginView.as_view(template_name='alumnos/login.html'), name='login'),
    #path('logout/', views.logout_view, name='logout'),
    path('registro/', views.registro, name='registro'),
    path('registrar/', views.registrar_alumno, name='registrar_alumno'),
    path('alumnos/<int:pk>/', views.detalle_alumno, name='detalle_alumno'),
    path('alumnos/nuevo/', views.registrar_alumno, name='nuevo_alumno'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]

from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.lista_alumnos, name='lista_alumnos'),
    path('login/', auth_views.LoginView.as_view(template_name='alumnos/login.html'), name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('registro/', views.registro, name='registro'),
    path('registrar/', views.registrar_alumno, name='registrar_alumno'),
    path('alumnos/<int:pk>/', views.detalle_alumno, name='detalle_alumno'),
    path('alumnos/nuevo/', views.nuevo_alumno, name='nuevo_alumno'),
]