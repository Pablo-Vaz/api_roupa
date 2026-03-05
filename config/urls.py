from django.contrib import admin
from django.urls import path, include
from core.views import ProdutoViewSet, CategoriaViewSet
from rest_framework import routers


router = routers.DefaultRouter()

router.register('produtos', ProdutoViewSet, basename='Produtos')
router.register('categorias', CategoriaViewSet, basename='Categorias')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(router.urls)),
]
