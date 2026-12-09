from django.urls import path
from . import views

urlpatterns = [
    path('platos/', views.listado_platos, name='listado_platos'),
]