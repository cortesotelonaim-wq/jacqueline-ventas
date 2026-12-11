from django.urls import path
from . import views

app_name = 'app_artista'

urlpatterns = [
    path('', views.listar_disponibles, name='disponibles'),
    path('vendidas/', views.listar_vendidas, name='vendidas'),
    path('producto/<int:producto_id>/', views.detalle_producto, name='detalle'),
    path('crear/', views.crear_producto, name='crear'),
    path('editar/<int:producto_id>/', views.editar_producto, name='editar'),
    path('borrar/<int:producto_id>/', views.borrar_producto, name='borrar'),
]