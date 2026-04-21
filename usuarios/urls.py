from django.urls import path
from . import views

urlpatterns = [
    # GET — lista todos os usuários
    path('usuarios/', views.listar_usuarios, name='listar-usuarios'),

    # GET — busca usuário por ID (retorna 404 se não existir)
    path('usuarios/<int:id>/', views.buscar_usuario_por_id, name='buscar-usuario'),
]
