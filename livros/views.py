from django.http import JsonResponse
from .models import Livro


def listar_livros(request):
    """
    GET /api/livros/
    Retorna todos os livros, incluindo o nome do usuário responsável.
    """
    livros = Livro.objects.select_related('usuario_responsavel').all()

    dados = [
        {
            'id':                   livro.id,
            'titulo':               livro.titulo,
            'autor':                livro.autor,
            'isbn':                 livro.isbn,
            'ano_publicacao':       livro.ano_publicacao,
            'numero_paginas':       livro.numero_paginas,
            'genero':               livro.get_genero_display(),
            'status':               livro.get_status_display(),
            'sinopse':              livro.sinopse,
            'data_cadastro':        livro.data_cadastro.strftime('%d/%m/%Y %H:%M'),
            # Retorna o nome do responsável ou null se não houver nenhum
            'usuario_responsavel':  livro.usuario_responsavel.nome
                                    if livro.usuario_responsavel else None,
        }
        for livro in livros
    ]

    return JsonResponse(dados, safe=False)


def listar_livros_disponiveis(request):
    """
    GET /api/livros/disponiveis/
    Retorna apenas os livros com status = 'disponivel'.
    """
    livros = Livro.objects.select_related('usuario_responsavel').filter(
        status=Livro.STATUS_DISPONIVEL
    )

    dados = [
        {
            'id':                  livro.id,
            'titulo':              livro.titulo,
            'autor':               livro.autor,
            'isbn':                livro.isbn,
            'ano_publicacao':      livro.ano_publicacao,
            'numero_paginas':      livro.numero_paginas,
            'genero':              livro.get_genero_display(),
            'status':              livro.get_status_display(),
            'sinopse':             livro.sinopse,
            'data_cadastro':       livro.data_cadastro.strftime('%d/%m/%Y %H:%M'),
            'usuario_responsavel': livro.usuario_responsavel.nome
                                   if livro.usuario_responsavel else None,
        }
        for livro in livros
    ]

    return JsonResponse(dados, safe=False)