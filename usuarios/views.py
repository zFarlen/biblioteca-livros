from django.http import JsonResponse
from .models import Usuario


def listar_usuarios(request):
    """
    GET /api/usuarios/
    Retorna todos os usuários cadastrados.
    """
    usuarios = Usuario.objects.all()

    dados = [
        {
            'id':           usuario.id,
            'nome':         usuario.nome,
            'email':        usuario.email,
            'ativo':        usuario.ativo,
            'data_criacao': usuario.data_criacao.strftime('%d/%m/%Y %H:%M'),
        }
        for usuario in usuarios
    ]

    return JsonResponse(dados, safe=False)


def buscar_usuario_por_id(request, id):
    """
    GET /api/usuarios/<id>/
    Retorna um usuário pelo ID ou 404 se não existir.
    """
    try:
        usuario = Usuario.objects.get(pk=id)
    except Usuario.DoesNotExist:
        return JsonResponse({'erro': 'Usuário não encontrado.'}, status=404)

    dados = {
        'id':           usuario.id,
        'nome':         usuario.nome,
        'email':        usuario.email,
        'ativo':        usuario.ativo,
        'data_criacao': usuario.data_criacao.strftime('%d/%m/%Y %H:%M'),
    }

    return JsonResponse(dados)
