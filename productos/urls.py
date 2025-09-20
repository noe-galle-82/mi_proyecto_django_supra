from django.urls import path
from .views import *
urlpatterns = [
    # Aquí puedes agregar las rutas específicas para la aplicación "productos"
    path('', ProductoViewSet.as_view({'get': 'list', 'post': 'create'}), name='producto-list'),
    path('<int:pk>/', ProductoViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}), name='producto-detail'),
]