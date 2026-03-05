from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal
from datetime import datetime, timezone


class Categoria(models.Model):
    nome = models.CharField(blank=False,null=False, max_length=100)
    descricao = models.CharField(blank=True, null=True, max_length=500)
    criado_em = models.DateTimeField()
    atualizado_em = models.DateTimeField()
    def __str__(self):
        return self.nome


class Produto(models.Model):
    nome = models.CharField(max_length=255)
    descricao = models.CharField(blank=True, null=True, max_length=1000)
    preco = models.DecimalField(
        decimal_places=2,
        max_digits=10,
        validators=[MinValueValidator(Decimal('0.00'))]
    )
    quantidade_estoque = models.PositiveIntegerField()
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    imagem = models.ImageField(upload_to='produtos/')
    criado_em = models.DateTimeField(datetime.now(timezone.utc))
    atualizado_em = models.DateTimeField()

    def __str__(self):
        return self.nome


