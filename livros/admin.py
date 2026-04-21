from django.contrib import admin
from .models import Livro


@admin.register(Livro)
class LivroAdmin(admin.ModelAdmin):
    # Colunas exibidas na listagem
    list_display  = ('titulo', 'autor', 'genero', 'status', 'ano_publicacao', 'numero_paginas')

    # Filtros laterais
    list_filter   = ('status', 'genero')

    # Barra de busca
    search_fields = ('titulo', 'autor', 'isbn')

    # Campo de status editável direto na lista
    list_editable = ('status',)

    # Organização do formulário de cadastro
    fieldsets = (
        ('Informações do Livro', {
            'fields': ('titulo', 'autor', 'isbn', 'ano_publicacao', 'numero_paginas')
        }),
        ('Classificação', {
            'fields': ('genero', 'status')
        }),
        ('Descrição', {
            'fields': ('sinopse',)
        }),
    )
