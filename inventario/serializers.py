from rest_framework import serializers
from .models import Produto, Categoria, MovimentoStoque

class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = '__all__'

class ProdutoSerializer(serializers.ModelSerializer):
    categoria = CategoriaSerializer(read_only=True)
    categoria_id = serializers.PrimaryKeyRelatedField(
        queryset=Categoria.objects.all(),
        source='categoria',
        write_only=True
    )

    class Meta:
        model = Produto
        fields = ['id', 'nome', 'quantidade', 'categoria', 'categoria_id']

class ProdutoNestedSerializer(serializers.ModelSerializer):
    class Meta:
        model = Produto
        fields = ['id', 'nome']
class MovimentoStoqueSerializer(serializers.ModelSerializer):
    produto = ProdutoNestedSerializer(read_only=True)  
    produto_id = serializers.PrimaryKeyRelatedField(
        queryset=Produto.objects.all(), write_only=True, source='produto'
    )
    usuario = serializers.HiddenField(default=serializers.CurrentUserDefault()) 

    class Meta:
        model = MovimentoStoque
        fields = '__all__'

    def validate(self, data):
        produto = data['produto']
        quantidade = data['quantidade']
        tipo = data['movimento_tipo']

        if tipo == 'OUT' and quantidade > produto.quantidade:
            raise serializers.ValidationError({
                'quantidade': 'Quantidade de saída maior do que o estoque disponível.'
            })

        return data
