# Projecto-Final-Programacao-web
API REST – Sistema de Controle de Estoque

Este projecto é a parte Back-end de um sistema de gestão de estoque, desenvolvido com Django REST Framework no backend e Vue 3 no frontend, permitindo controlar produtos, categorias, movimentações.

**Tecnologias Utilizadas**
**Backend**
Python – linguagem principal do servidor
Django – framework web
Django REST Framework (DRF) – criação da API REST
SQLite – banco de dados (configurável)
JWT Authentication – autenticação por tokens


**Funcionalidades do Sistema**
+ Gestão de Categorias
Permite criar, listar, actualizar e remover categorias de produtos.
+ Gestão de Produtos
Cadastrar produtos
Associar produtos a categorias
Controlar quantidade em estoque
Actualizar e remover produtos

+ Movimentações de Estoque
Registar entrada e saída de produtos, controlando:
Produto movimentado
Tipo de movimento (IN / OUT)
Quantidade
Data e hora da operação

+ Autenticação de Usuários
Sistema de login:
Autenticação via token JWT
Proteção de rotas no frontend
Controle de acesso às funcionalidades

Endpoints Principais da API
+Autenticação
POST	/api/login/ : Realiza login e retorna token de acesso

Categorias
+ GET	/api/categorias/ : Listar categorias;
+ POST	/api/categorias/ : Criar categoria;
+ PUT	/api/categorias/{id}/ : Actualizar categoria;
+ DELETE	/api/categorias/{id}/ : Excluir categoria;

Produtos
+ GET	/api/produtos/ : Listar produtos
+ POST	/api/produtos/ : Criar produto
+ PUT	/api/produtos/{id}/ : Actualizar produto
+ DELETE	/api/produtos/{id}/ : Excluir produto

**Movimentações de Estoque**
+ GET	/api/movimentacoes/ : Listar movimentações
+ POST	/api/movimentacoes/ : Registar entrada/saída
+ DELETE	/api/movimentacoes/{id}/ : Excluir movimentação

Configuração e Execução
**Backend**
**Primeiramtne, deve-se excluir a pasta env dentro de back-end**
+ python -m venv venv
+ venv\Scripts\activate
+ pip install -r requirements.txt
+ python manage.py migrate
+ python manage.py createsuperuser
+ python manage.py runserver



Acesse no navegador:
http://localhost:5173

Licença

Este projeto é distribuído sob a licença MIT, permitindo uso livre, modificação e distribuição.

