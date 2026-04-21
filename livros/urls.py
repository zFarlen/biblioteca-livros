from django.urls import path
from . import views

urlpatterns = [
    path('livros/', views.listar_livros, name='listar-livros'),
    path('livros/disponiveis/', views.listar_livros_disponiveis, name='listar-livros-disponiveis'),
]