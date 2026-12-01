# API de Chamados — Semana 02

**Estudante:** Onofre Simiao de Araujo

## Objetivo

Nesta atividade, dei continuidade à API de chamados da semana anterior. Agora ela permite cadastrar chamados, visualizar todos os chamados cadastrados e consultar um chamado pelo seu número de identificação.

Os chamados ficam guardados na memória enquanto a aplicação estiver funcionando. Se o servidor for reiniciado, os dados serão apagados.

## Como instalar

Para instalar as dependências do projeto:

```bash
uv sync --locked
```

## Como executar

No terminal do Codespaces:

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

## Como acessar

Depois de iniciar a aplicação, use:

http://localhost:5000/

Se estiver tudo certo, aparecerá a seguinte mensagem:

```json
{
  "mensagem": "API de chamados em funcionamento"
}
```

## Cadastro de chamados

Para cadastrar um chamado, envie uma requisição `POST` para:

http://localhost:5000/chamados

Exemplo de dados para cadastro:

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

Após o cadastro, a API retorna os dados do chamado, incluindo seu número de identificação e o status inicial `aberto`.

## Consultar chamados

- `GET /chamados` — mostra todos os chamados cadastrados.
- `GET /chamados/1` — consulta o chamado pelo número de identificação. Neste exemplo, o número é 1.
