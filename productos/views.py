from rest_framework import viewsets
from .models import Producto
from .serializers import ProductoSerializer
from rest_framework.response import Response
# Create your views here.


class ProductoViewSet(viewsets.ModelViewSet):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer

    def traerProductos(self, request):
        productos = self.get_queryset()
        serializer = self.get_serializer(productos, many=True)
        return Response(serializer.data)
    
    def traerProducto(self, request, pk=None):
        producto = self.get_object()
        serializer = self.get_serializer(producto)
        return Response(serializer.data)    