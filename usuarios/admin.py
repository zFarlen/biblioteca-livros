from django.contrib import admin
from .models import Usuario


@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display  = ('nome', 'email', 'ativo', 'data_criacao')
    list_filter   = ('ativo',)
    search_fields = ('nome', 'email')
    list_editable = ('ativo',)
