# 📚 Sistema de Biblioteca de Livros (SBL)

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Django](https://img.shields.io/badge/Django-4.2-green?logo=django)

## 📖 Sobre o Sistema

O **SBL (Sistema de Biblioteca de Livros)** é uma API REST desenvolvida em Django que permite gerenciar o acervo de uma biblioteca. Com ele é possível cadastrar livros, controlar a disponibilidade do acervo e vincular um usuário responsável a cada livro.

---

## ✨ Funcionalidades

- 📋 Listar todos os livros do acervo
- 🟢 Filtrar livros disponíveis para empréstimo
- 👤 Cadastro de usuários responsáveis
- 🔍 Buscar usuário por ID

---

## 🗄️ Dados Armazenados

### Livro
| Campo | Tipo | Descrição |
|---|---|---|
| titulo | CharField | Título do livro |
| autor | CharField | Nome do autor |
| isbn | CharField | Código ISBN único |
| ano_publicacao | IntegerField | Ano de publicação |
| numero_paginas | IntegerField | Quantidade de páginas |
| sinopse | TextField | Resumo do livro |
| genero | CharField | Gênero literário |
| status | CharField | Disponível, Emprestado ou Reservado |
| usuario_responsavel | ForeignKey | Usuário responsável pelo livro |

### Usuário
| Campo | Tipo | Descrição |
|---|---|---|
| nome | CharField | Nome do usuário |
| email | EmailField | E-mail único |
| ativo | BooleanField | Se o usuário está ativo |
| data_criacao | DateTimeField | Data de cadastro |

---

## 🚀 Como Rodar o Projeto

```bash
# 1. Clone o repositório
git clone https://github.com/seu-usuario/biblioteca-livros.git
cd biblioteca-livros

# 2. Crie e ative o ambiente virtual
python -m venv venv
venv\Scripts\activate

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Aplique as migrações
python manage.py makemigrations
python manage.py migrate

# 5. Crie o superusuário
python manage.py createsuperuser

# 6. Inicie o servidor
python manage.py runserver
```

---

## 🔗 Endpoints da API

| Método | URL | Descrição |
|---|---|---|
| GET | /api/livros/ | Retorna todos os livros |
| GET | /api/livros/disponiveis/ | Retorna livros disponíveis |
| GET | /api/usuarios/ | Retorna todos os usuários |
| GET | /api/usuarios/<id>/ | Retorna usuário por ID |

---

## 🛠️ Tecnologias

- Python
- Django 4.2
- Django REST Framework
- SQLite