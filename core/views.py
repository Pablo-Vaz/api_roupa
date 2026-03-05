from core.models import Produto, Categoria
from core.serializers import ProdutoSerializer, CategoriaSerializer
from rest_framework import viewsets, generics

class ProdutoViewSet(viewsets.ModelViewSet):
    queryset = Produto.objects.all().order_by('nome')
    serializer_class = ProdutoSerializer


class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Produto.objects.all().order_by('id')
    serializer_class = CategoriaSerializer