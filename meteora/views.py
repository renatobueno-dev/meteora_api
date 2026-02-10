# meteora_api/meteora/views.py

from django.shortcuts import render
from rest_framework import viewsets
from .models import Categoria, Produto
from .serializers import CategoriaSerializer, ProdutoSerializer


class CategoriaViewSet(viewsets.ModelViewSet):
    """
    Endpoint que representa as categorias de produtos.
    Permite listar, criar, recuperar, atualizar e deletar categorias.
        Busca disponível:
    - nome: busca categorias pelo nome (ex: ?search=eletrônicos)
    Paginação:
    - 20 categorias por página (ex: ?page=2)
    """

    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer


class ProdutoViewSet(viewsets.ModelViewSet):
    """
    Endpoint que representa os produtos.
    Permite listar, criar, recuperar, atualizar e deletar produtos.
    Filtros disponíveis:
    - categoria: filtra produtos por categoria (ex: ?categoria=1)
    - preco: filtra produtos por preço (ex: ?preco=19.99)
    Busca disponível:
    - nome: busca produtos pelo nome (ex: ?search=camiseta)
    Paginação:
    - 20 produtos por página (ex: ?page=2)
    """

    queryset = Produto.objects.all()
    serializer_class = ProdutoSerializer
    filterset_fields = ["categoria", "preco"]
    search_fields = ["nome"]
