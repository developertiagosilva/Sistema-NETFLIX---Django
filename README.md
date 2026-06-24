# OBJETIVO DO SISTEMA
## Criar uma página HTML onde:

- o usuário digita um ID
- o Django procura o cliente
- mostra:
### nome
### email
### plano


# 🎬 Sistema NETFLIX - Django

## 📚 Objetivo do Projeto

Este projeto foi desenvolvido com finalidade acadêmica para estudo de desenvolvimento web utilizando o framework Django.

O sistema simula um pequeno gerenciamento de assinaturas da Netflix, permitindo:

* cadastrar clientes
* buscar clientes pelo ID
* visualizar nome, email e plano
* navegar entre páginas utilizando rotas Django

---

# 🚀 Tecnologias Utilizadas

* Python 3
* Django
* HTML5
* SQLite3

---

# 🧠 Conceitos Estudados

Durante o desenvolvimento deste projeto foram aplicados diversos conceitos importantes do Django e do desenvolvimento backend.

## 🔹 Programação Orientada a Objetos (POO)

Utilização de:

* Classes
* Objetos
* Construtores (`__init__`)
* Atributos

Exemplo:

```python
class Cliente(models.Model):

    nome = models.CharField(max_length=100)

    email = models.EmailField()

    plano = models.CharField(max_length=50)
```

---

# 🔹 Models

Os Models representam tabelas do banco de dados.

Conceitos estudados:

* `models.Model`
* `CharField`
* `EmailField`
* ORM do Django

---

# 🔹 Banco de Dados SQLite

O Django utiliza SQLite por padrão.

Foi aprendido:

* criação automática de tabelas
* migrations
* persistência de dados

Comandos utilizados:

```bash
python manage.py makemigrations
python manage.py migrate
```

---

# 🔹 Views

As Views são responsáveis pela lógica do sistema.

Conceitos estudados:

* `render()`
* `redirect()`
* `request.GET`
* `request.POST`

---

# 🔹 Templates HTML

Foi utilizado o sistema de templates do Django.

Conceitos estudados:

* variáveis dinâmicas
* estruturas condicionais
* renderização de dados

Exemplo:

```html
{{ cliente.nome }}
```

---

# 🔹 URLs

Sistema de rotas do Django.

Conceitos aplicados:

```python
path('', home),
path('buscar/', buscar_cliente),
path('cadastro/', cadastrar_cliente),
```

---

# 🔹 Formulários HTML

Utilização de formulários para envio de dados ao backend.

Conceitos estudados:

* método GET
* método POST
* `csrf_token`

---

# 🔹 CRUD

O projeto iniciou a construção de um CRUD.

## Funcionalidades implementadas

✅ Create (Cadastro)

✅ Read (Busca)

---

# 📂 Estrutura do Projeto

```text
projetoNetFlix/
│
├── appNetFlix/
│   │
│   ├── migrations/
│   ├── templates/
│   │   ├── home.html
│   │   ├── cadastro.html
│   │   └── buscar.html
│   │
│   ├── admin.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── db.sqlite3
├── manage.py
```

---

# 🎯 Funcionalidades do Sistema

## 🏠 Página Inicial

* mensagem de boas-vindas
* navegação entre páginas

---

## 👤 Cadastro de Cliente

Permite cadastrar:

* nome
* email
* plano

Os dados são salvos no banco SQLite.

---

## 🔍 Busca de Cliente

Busca clientes utilizando o ID.

Exibe:

* nome
* email
* plano

---

# 🧪 Como Executar o Projeto

## 1. Clonar o repositório

```bash
git clone URL_DO_REPOSITORIO
```

---

## 2. Entrar na pasta

```bash
cd projetoNetFlix
```

---

## 3. Criar ambiente virtual

```bash
python -m venv .venv
```

---

## 4. Ativar ambiente virtual

### Windows

```bash
.venv\Scripts\activate
```

---

## 5. Instalar Django

```bash
pip install django
```

---

## 6. Executar migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## 7. Rodar servidor

```bash
python manage.py runserver
```

---

# 🌐 Acesso

Abrir no navegador:

```text
http://127.0.0.1:8000
```

---

# 📖 Aprendizados Obtidos

Este projeto proporcionou aprendizado em:

* arquitetura MVT do Django
* integração backend + frontend
* manipulação de banco de dados
* criação de rotas
* renderização dinâmica
* organização de aplicações web

---

# 🔥 Melhorias Futuras

* estilização com CSS
* Bootstrap
* login de usuários
* edição de clientes
* exclusão de clientes
* dashboard administrativo
* sistema de autenticação

---

# 👨‍💻 Autor

Projeto desenvolvido para fins de estudo e aprendizado em Django e desenvolvimento web backend.
