# API de Usuários 🔐

API REST para gerenciamento de usuários com autenticação JWT e senhas criptografadas com bcrypt.

## Estrutura do Projeto

```
QA-Projeto/
├── app.py                  # Ponto de entrada da aplicação
├── config.py               # Configurações (JWT, banco, etc.)
├── database.py             # Instância do SQLAlchemy
├── requirements.txt        # Dependências Python
├── users.db                # Banco de dados SQLite (gerado ao executar)
├── colab_teste_api.ipynb   # Notebook Google Colab para testes
├── models/
│   └── user_model.py       # Model do usuário
└── routes/
    ├── auth_routes.py      # Cadastro e login
    └── user_routes.py      # Perfil e admin
```

## Como Executar

### 1. Instalar dependências

```bash
pip install -r requirements.txt
```

### 2. Rodar a API

```bash
python app.py
```

A API estará disponível em: `http://127.0.0.1:5000`

---

## Endpoints

### 🌐 Públicos

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| `GET` | `/api/health` | Health check |
| `POST` | `/api/auth/register` | Cadastrar usuário |
| `POST` | `/api/auth/login` | Login e obter token JWT |

### 🔒 Autenticados (requer `Authorization: Bearer <token>`)

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| `GET` | `/api/users/me` | Ver perfil próprio |
| `PUT` | `/api/users/me` | Editar nome, e-mail ou senha |
| `DELETE` | `/api/users/me` | Deletar conta própria |

### 👑 Admin only

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| `GET` | `/api/users/` | Listar todos os usuários |
| `GET` | `/api/users/<id>` | Ver usuário pelo ID |
| `DELETE` | `/api/users/<id>` | Deletar usuário pelo ID |

---

## Exemplos de Requisição (Postman)

### Cadastrar Usuário
```
POST http://127.0.0.1:5000/api/auth/register
Content-Type: application/json

{
  "name": "Lucas Teste",
  "email": "lucas@teste.com",
  "password": "senha123",
  "role": "user"
}
```

### Login
```
POST http://127.0.0.1:5000/api/auth/login
Content-Type: application/json

{
  "email": "lucas@teste.com",
  "password": "senha123"
}
```

### Ver perfil (com token)
```
GET http://127.0.0.1:5000/api/users/me
Authorization: Bearer <token_obtido_no_login>
```

### Editar perfil
```
PUT http://127.0.0.1:5000/api/users/me
Authorization: Bearer <token>
Content-Type: application/json

{
  "name": "Novo Nome",
  "password": "novasenha456"
}
```

---

## Segurança
- ✅ Senhas armazenadas com **bcrypt** (hash + salt)
- ✅ Autenticação via **JWT** (válido por 2 horas)
- ✅ Controle de acesso por **role** (`user` / `admin`)
- ✅ Banco SQLite local (nenhuma instalação extra necessária)

---

## Testar no Google Colab

1. Abra o arquivo `colab_teste_api.ipynb` no Google Colab
2. Para testar com a API local, instale o [ngrok](https://ngrok.com/download) e execute `ngrok http 5000`
3. Cole a URL pública do ngrok como `BASE_URL` no notebook
4. Execute as células em ordem

---

## Códigos de Status HTTP

| Código | Significado |
|--------|-------------|
| `200` | Sucesso |
| `201` | Criado com sucesso |
| `400` | Dados inválidos |
| `401` | Não autenticado |
| `403` | Sem permissão (não é admin) |
| `404` | Não encontrado |
| `409` | Conflito (e-mail duplicado) |
