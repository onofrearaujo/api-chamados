# API de Chamados — Semana 03

**Estudante:** Onofre Simiao de Araujo

## Objetivo

Nesta atividade, continuei a API de chamados das semanas anteriores. Agora é possível cadastrar, listar, consultar, atualizar e excluir chamados. Também adicionei a documentação das operações usando Flasgger.

Os chamados ficam guardados na memória enquanto a aplicação estiver funcionando. Se o servidor for reiniciado, os dados serão apagados.

## Como instalar

No terminal, dentro da pasta do projeto, execute:

```bash
uv lock
uv sync --locked
```

O comando `uv lock` atualiza o arquivo `uv.lock` com as dependências desta versão do projeto. Depois, `uv sync --locked` instala as dependências usando esse arquivo.

## Como executar

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

## Endereços

- API: http://localhost:5000/
- Documentação Swagger: http://localhost:5000/apidocs/
- Especificação JSON: http://localhost:5000/apispec_1.json

## Operações disponíveis

- `GET /` — verifica se a API está funcionando.
- `POST /chamados` — cadastra um chamado. O status inicial é `aberto`.
- `GET /chamados` — mostra todos os chamados.
- `GET /chamados/{id}` — consulta um chamado pelo ID.
- `PUT /chamados/{id}` — atualiza título, descrição, solicitante, status e prioridade.
- `DELETE /chamados/{id}` — exclui um chamado.

## Exemplo para cadastrar

Envie uma requisição `POST` para `http://localhost:5000/chamados` com este JSON:

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

## Testes

Os testes manuais foram realizados pela Swagger UI. Os resultados observados estão registrados em `TESTES.md`.
