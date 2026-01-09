from django.urls import path
from .views import (
    ProdutoListarCriarView,
    ProdutoRetrieveUpdateDeleteView,
    CategoriaListarCriarView,
    CategoriaRetrieveUpdateDeleteView,
    MovimentoStoqueListarCriarView,
    MovimentoStoqueRetrieveDeleteView,
)

urlpatterns = [
    path('produtos/', ProdutoListarCriarView.as_view()),
    path('produtos/<int:pk>/', ProdutoRetrieveUpdateDeleteView.as_view()),
    path('categorias/', CategoriaListarCriarView.as_view()),
    path('categorias/<int:pk>/', CategoriaRetrieveUpdateDeleteView.as_view()),
    path('movimentacoes/', MovimentoStoqueListarCriarView.as_view()),
    path('movimentacoes/<int:pk>/', MovimentoStoqueRetrieveDeleteView.as_view()), 
]
