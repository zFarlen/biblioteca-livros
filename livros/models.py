from django.db import models


class Livro(models.Model):

    # ── Choices de Gênero ──────────────────────────────────────────────────
    GENERO_FICCAO_CIENTIFICA = 'ficcao_cientifica'
    GENERO_ROMANCE           = 'romance'
    GENERO_TERROR            = 'terror'
    GENERO_FANTASIA          = 'fantasia'
    GENERO_NAO_FICCAO        = 'nao_ficcao'
    GENERO_BIOGRAFIA         = 'biografia'
    GENERO_SUSPENSE          = 'suspense'
    GENERO_AVENTURA          = 'aventura'

    GENERO_CHOICES = [
        (GENERO_FICCAO_CIENTIFICA, 'Ficção Científica'),
        (GENERO_ROMANCE,           'Romance'),
        (GENERO_TERROR,            'Terror'),
        (GENERO_FANTASIA,          'Fantasia'),
        (GENERO_NAO_FICCAO,        'Não-Ficção'),
        (GENERO_BIOGRAFIA,         'Biografia'),
        (GENERO_SUSPENSE,          'Suspense'),
        (GENERO_AVENTURA,          'Aventura'),
    ]

    # ── Choices de Status ─────────────────────────────────────────────────
    STATUS_DISPONIVEL = 'disponivel'
    STATUS_EMPRESTADO = 'emprestado'
    STATUS_RESERVADO  = 'reservado'

    STATUS_CHOICES = [
        (STATUS_DISPONIVEL, 'Disponível'),
        (STATUS_EMPRESTADO, 'Emprestado'),
        (STATUS_RESERVADO,  'Reservado'),
    ]

    # ── Campos originais ──────────────────────────────────────────────────
    titulo         = models.CharField(max_length=200, verbose_name='Título')
    autor          = models.CharField(max_length=150, verbose_name='Autor')
    isbn           = models.CharField(max_length=20, unique=True, verbose_name='ISBN')
    ano_publicacao = models.IntegerField(verbose_name='Ano de Publicação')
    numero_paginas = models.IntegerField(verbose_name='Número de Páginas')
    sinopse        = models.TextField(verbose_name='Sinopse')
    genero         = models.CharField(max_length=30, choices=GENERO_CHOICES, default=GENERO_FICCAO_CIENTIFICA, verbose_name='Gênero')
    status         = models.CharField(max_length=15, choices=STATUS_CHOICES, default=STATUS_DISPONIVEL, verbose_name='Status')
    data_cadastro  = models.DateTimeField(auto_now_add=True, verbose_name='Data de Cadastro')

    # ── NOVO CAMPO: usuário responsável pelo livro ────────────────────────
    # null=True  → pode ficar sem usuário vinculado no banco
    # blank=True → campo opcional no Admin
    # on_delete=SET_NULL → se o usuário for deletado, o livro NÃO é excluído
    usuario_responsavel = models.ForeignKey(
        'usuarios.Usuario',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='livros',
        verbose_name='Usuário Responsável',
    )

    class Meta:
        verbose_name        = 'Livro'
        verbose_name_plural = 'Livros'
        ordering            = ['titulo']

    def __str__(self):
        return f'{self.titulo} — {self.autor} ({self.ano_publicacao})'