from django.contrib import admin
from core.models import Produto, Categoria

class Categorias(admin.ModelAdmin):
    list_display = ('nome', 'descricao', 'atualizado_em',)
    list_display_links = ('nome',)
    list_per_page = 20
admin.site.register(Categoria,Categorias)


class Produtos(admin.ModelAdmin):
    list_display = ('nome', 'descricao', 'preco', 'quantidade_estoque', 'categoria', 'imagem',)
    list_display_links = ('nome', 'categoria', 'preco',)
    list_per_page = 20

admin.site.register(Produto, Produtos)