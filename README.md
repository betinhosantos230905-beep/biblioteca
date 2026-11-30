# Biblioteca - API REST

API REST para cadastro de leitores, livros e empréstimos, desenvolvida com Django,
Django REST Framework, PostgreSQL e Docker.

## Identificação

- Nome: **Roberto dos Santos Correa**
- Matrícula: **202421670**
- GitHub: **https://github.com/betinhosantos230905-beep/biblioteca**
- Docker Hub: **PREENCHER LINK DA IMAGEM**

## Requisitos

- Git
- Docker Desktop com Docker Compose

## Como executar

1. Clone o repositório e entre na pasta:

   ```bash
   git clone https://github.com/betinhosantos230905-beep/biblioteca.git
   cd biblioteca
   ```

2. Crie o arquivo `.env` a partir do exemplo:

   ```bash
   cp .env.example .env
   ```

   No Windows PowerShell, use:

   ```powershell
   Copy-Item .env.example .env
   ```

3. Suba o banco e a API:

   ```bash
   docker compose up --build
   ```

4. Acesse a API em `http://localhost:8000/api/livros/`.

As migrations são aplicadas automaticamente quando o serviço `web` inicia. O banco
PostgreSQL é mantido no volume nomeado `postgres_data`.

## Rotas principais

| Método | Rota | Descrição |
|---|---|---|
| GET, POST | `/api/livros/` | Lista ou cria livros |
| GET, PUT, PATCH, DELETE | `/api/livros/<id>/` | Consulta ou altera um livro |
| GET, POST | `/api/leitores/` | Lista ou cria leitores |
| GET, PUT, PATCH, DELETE | `/api/leitores/<id>/` | Consulta ou altera um leitor |
| GET, POST | `/api/emprestimos/` | Lista ou cria empréstimos |
| GET, PUT, PATCH, DELETE | `/api/emprestimos/<id>/` | Consulta ou altera um empréstimo |
| GET | `/api/emprestimos/ativos/` | Lista empréstimos ativos |
| GET | `/api/emprestimos/?status=DEVOLVIDO` | Filtra empréstimos por status |

## Exemplos de JSON

Livro:

```json
{
  "titulo": "Dom Casmurro",
  "autor": "Machado de Assis",
  "genero": "FICCAO",
  "ano_publicacao": 1899
}
```

Leitor:

```json
{
  "nome": "Maria Souza",
  "email": "maria@example.com",
  "senha": "uma-senha-segura"
}
```

Empréstimo:

```json
{
  "data_emprestimo": "2026-11-30",
  "data_devolucao": "2026-12-14",
  "status": "EMPRESTADO",
  "leitor": 1,
  "livro": 1
}
```

## Imagem no Docker Hub

Depois que a imagem for publicada, ela poderá ser baixada com:

```bash
docker pull SEU_USUARIO/biblioteca-web:v1
```

O arquivo `.env` contém apenas configurações locais e está protegido pelo `.gitignore`.
Antes de publicar, substitua a chave e a senha por valores fortes.
