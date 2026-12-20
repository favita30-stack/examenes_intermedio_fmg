from django.urls import path
from . import views

urlpatterns = [
    path('platos/', views.listado_platos, name='listado_platos'),

    path('pedidos/', views.PedidoListView.as_view(), name='pedido_list'),
    path('pedidos/estadisticas/', views.estadisticas_pedidos, name='estadisticas_pedidos'),
    path('pedidos/<int:pk>/', views.PedidoDetailView.as_view(), name='pedido_detail'),
]