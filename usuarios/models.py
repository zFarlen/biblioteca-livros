from django.db import models


class Usuario(models.Model):
    nome         = models.CharField(max_length=150, verbose_name='Nome')
    email        = models.EmailField(unique=True, verbose_name='E-mail')
    ativo        = models.BooleanField(default=True, verbose_name='Ativo')
    data_criacao = models.DateTimeField(auto_now_add=True, verbose_name='Data de Criação')

    class Meta:
        verbose_name        = 'Usuário'
        verbose_name_plural = 'Usuários'
        ordering            = ['nome']

    def __str__(self):
        return self.nome