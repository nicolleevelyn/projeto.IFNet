# IFNet — estudos de Redes de Computadores

Site de estudos desenvolvido com Python, Flask, SQLite e Bootstrap. O professor pode cadastrar, editar e excluir conteúdos, vídeos e exercícios. Estudantes podem visualizar os materiais, assitir videos e resolver exercicios.

## Requisitos
Python 3.13 ou compatível com as dependências do projeto.
Git
Visual Studio Code ou outro editor de código.
Um navegador atualizado.
Acesso à internet para carregar Bootstrap e ícones do CDN

## Como executar no Windows (VS Code)

Abra o terminal na pasta `IFNet` e execute:

```command prompt
python -m venv venv
.venv\Scripts\Activate.bat
pip install -r requirements.txt
python run.py
```

Acesse `http://127.0.0.1:5000` no navegador. O arquivo SQLite será criado automaticamente em `instance/ifnet.db`.
Banco de dados

O IFNet utiliza um banco de dados relacional para armazenar as informações necessárias ao funcionamento da plataforma.

A aplicação utiliza:

SQLite: para o ambiente de desenvolvimento local.

PostgreSQL: para o ambiente de produção, hospedado no Supabase.

A integração com o banco de dados é realizada por meio do Flask-SQLAlchemy, permitindo que as operações sejam realizadas utilizando modelos e consultas em Python.

O Flask-Migrate é utilizado para gerenciar as alterações na estrutura do banco de dados.

## Primeira conta
A primeira conta cadastrada recebe o perfil de professor/administrador. Todas as contas seguintes são estudantes. Por isso, cadastre primeiro a conta do professor. O professor pode alterar perfis no menu Administração → Gerenciar usuários.

## Funções
- Cadastro e login com senha protegida por hash.
- Página inicial com atalhos para conteúdos, vídeos e exercícios.
- Área administrativa para criar, editar e excluir materiais.
- Área administrativa para alterar o perfil dos usuários.
- SQLite local, sem necessidade de instalar ou configurar MySQL.

## Estrutura principal

```text
IFNet/
│
├── app/
│   ├── __init__.py
│   ├── extensions.py
│   ├── forms.py
│   ├── models.py
│   ├── routes.py
│   │
│   ├── static/
│   │   ├── css/
│   │   ├── js/
│   │   └── images/
│   │
│   └── templates/
│       ├── base.html
│       ├── ...
│
├── migrations/
│   ├── versions/
│   ├── alembic.ini
│   ├── env.py
│   └── script.py.mako
│
├── instance/
│
├── config.py
├── run.py
├── requirements.txt
├── requirements.producao.txt
├── pyproject.toml
├── .env.example
└── README.md
```

## Observação importante
Este projeto é uma base escolar/de desenvolvimento. Antes de publicar na internet, temos que configurar uma `SECRET_KEY` forte, revise a criação da primeira conta administrativa e utilize HTTPS.
