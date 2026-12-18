# API de Chamados — Semana 04

**Estudante:** Onofre Simiao de Araujo

API Flask para cadastro, listagem, consulta, atualização e exclusão de chamados com persistência em SQLite.

## Requisitos e instalação

Python 3.10 ou superior e uv instalados. Na pasta do projeto, execute:

```bash
uv sync --locked
```

## Inicializar o banco

```bash
uv run flask --app app init-db
```

O comando cria `instance/chamados.sqlite` caso necessário e não apaga registros existentes.

## Executar

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

API: http://localhost:5000/ — Swagger: http://localhost:5000/apidocs/ — Especificação: http://localhost:5000/apispec_1.json

## Rotas

| Método | Rota | Resposta |
|---|---|---|
| GET | / | 200 |
| POST | /chamados | 201 ou 400 |
| GET | /chamados | 200 |
| GET | /chamados/{id} | 200 ou 404 |
| PUT | /chamados/{id} | 200, 400 ou 404 |
| DELETE | /chamados/{id} | 204 ou 404 |

### Cadastro (POST)

```json
{"titulo":"Impressora sem conexão","descricao":"Falha na rede","solicitante":"Ana","prioridade":"media"}
```

O ID é gerado pelo SQLite e o status inicial é aberto.

### Atualização (PUT)

Use o ID retornado no cadastro.

```json
{"titulo":"Impressora em reparo","descricao":"Cabo substituído","solicitante":"Ana","prioridade":"alta","status":"em_andamento"}
```

O ID original é preservado. Os campos obrigatórios devem ser textos não vazios. Consulte TESTES.md para o roteiro de verificação.
