from django.db import models
from django.contrib.auth.models import User

class Categoria(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome

class Produto(models.Model):
    nome = models.CharField(max_length=150)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name='produtos')
    quantidade = models.IntegerField(default=0)
    minimum_stock = models.IntegerField(default=5)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome

class MovimentoStoque(models.Model):
    IN = 'IN'
    OUT = 'OUT'

    MOVIMENTO_TIPO = [
        (IN, 'Entrada'),
        (OUT, 'Saída'),
    ]

    produto = models.ForeignKey(Produto, on_delete=models.CASCADE, related_name='movimentos')
    movimento_tipo = models.CharField(max_length=3, choices=MOVIMENTO_TIPO)
    quantidade = models.IntegerField()
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        
        if self.pk is None:  
            if self.movimento_tipo == 'IN':
                self.produto.quantidade += self.quantidade
            elif self.movimento_tipo == 'OUT':
                self.produto.quantidade -= self.quantidade
            self.produto.save()
        super().save(*args, **kwargs)

