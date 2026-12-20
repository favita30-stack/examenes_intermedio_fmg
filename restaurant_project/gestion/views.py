from django.db.models import Q
from django.shortcuts import render
from django.views.generic import DetailView, ListView

from .models import Pedido, Plato


# ---------- Primera práctica (no se toca) ----------
def listado_platos(request):
    platos = [
        {'nombre': 'Lomo Saltado', 'categoria': 'Fondo', 'precio': 32.00},
        {'nombre': 'Ceviche Clásico', 'categoria': 'Entrada', 'precio': 28.50},
        {'nombre': 'Causa Limeña', 'categoria': 'Entrada', 'precio': 16.00},
        {'nombre': 'Arroz con Pollo', 'categoria': 'Fondo', 'precio': 19.50},
        {'nombre': 'Arroz con Mariscos', 'categoria': 'Fondo', 'precio': 35.00},
        {'nombre': 'Suspiro a la Limeña', 'categoria': 'Postre', 'precio': 14.00},
    ]
    return render(request, 'gestion/platos.html', {'platos': platos})


# ---------- Segunda práctica ----------
def estadisticas_pedidos(request):
    platos_caros = Plato.objects.filter(precio__gt=20).order_by('-precio')

    pedidos_peruanos = Pedido.objects.select_related('comensal', 'mesero', 'plato').filter(
        Q(mesero__nacionalidad__icontains='peru') | Q(mesero__nacionalidad__icontains='perú')
    )

    contexto = {
        'platos_caros': platos_caros,
        'pedidos_peruanos': pedidos_peruanos,
        'total_pedidos': Pedido.objects.count(),
        'total_peruanos': pedidos_peruanos.count(),
    }
    return render(request, 'gestion/estadisticas_pedidos.html', contexto)


class PedidoListView(ListView):
    model = Pedido
    template_name = 'gestion/pedido_list.html'
    context_object_name = 'pedidos'

    def get_queryset(self):
        return Pedido.objects.select_related('comensal', 'mesero', 'plato').order_by('-fecha', '-id')

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto['total_pedidos'] = self.object_list.count()
        return contexto


class PedidoDetailView(DetailView):
    model = Pedido
    template_name = 'gestion/pedido_detail.html'
    context_object_name = 'pedido'