# Registro de Testes — Semana 03

**Projeto:** API de Chamados  
**Estudante:** Onofre Simiao de Araujo  
**Ferramenta utilizada:** Swagger UI (`http://localhost:5000/apidocs/`)  
**Resultado geral:** Todos os testes executados foram aprovados.

## Resultados dos testes

| Nº | Operação testada | Dados utilizados / verificação | Resultado observado | Situação |
|---:|---|---|---|---|
| 1 | `GET /chamados` | Listagem antes de cadastrar chamados | HTTP 200 e resposta `[]` | Aprovado |
| 2 | `POST /chamados` | Cadastro do chamado da impressora | HTTP 201; ID 1; status `aberto` | Aprovado |
| 3 | `POST /chamados` | Cadastro do chamado do computador | HTTP 201; ID 2; status `aberto` | Aprovado |
| 4 | `GET /chamados` | Listagem dos dois chamados | HTTP 200; retornou os IDs 1 e 2 | Aprovado |
| 5 | `GET /chamados/1` | Consulta do primeiro chamado | HTTP 200; retornou o chamado da Ana | Aprovado |
| 6 | `GET /chamados/2` | Consulta do segundo chamado | HTTP 200; retornou o chamado do Carlos | Aprovado |
| 7 | `PUT /chamados/1` | Atualização dos dados do chamado da impressora | HTTP 200; dados atualizados e ID 1 preservado | Aprovado |
| 8 | `GET /chamados/1` | Consulta após a atualização | HTTP 200; exibiu os dados atualizados | Aprovado |
| 9 | `GET /chamados/2` | Conferência do segundo chamado após atualizar o primeiro | HTTP 200; dados originais preservados | Aprovado |
| 10 | `DELETE /chamados/1` | Exclusão do primeiro chamado | HTTP 204; sem corpo na resposta | Aprovado |
| 11 | `GET /chamados/1` | Consulta do chamado excluído | HTTP 404; mensagem "Chamado não encontrado" | Aprovado |
| 12 | `PUT /chamados/333` | Tentativa de atualizar chamado inexistente | HTTP 404; mensagem "Chamado não encontrado" | Aprovado |
| 13 | `DELETE /chamados/333` | Tentativa de excluir chamado inexistente | HTTP 404; mensagem "Chamado não encontrado" | Aprovado |
| 14 | `GET /chamados` | Listagem depois da exclusão | HTTP 200; retornou somente o chamado de ID 2 | Aprovado |

## Dados enviados nos cadastros

### Cadastro 1 — Chamado da impressora

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

Resultado observado: HTTP 201. A API gerou o ID `1` e definiu o status como `aberto`.

### Cadastro 2 — Chamado do computador

```json
{
  "titulo": "Computador não liga",
  "descricao": "O computador da recepção não está ligando.",
  "solicitante": "Carlos",
  "prioridade": "alta"
}
```

Resultado observado: HTTP 201. A API gerou o ID `2` e definiu o status como `aberto`.

## Dados enviados na atualização

### Atualização do chamado de ID 1

```json
{
  "titulo": "Impressora voltou a funcionar",
  "descricao": "O cabo de rede foi substituído e a impressora voltou a conectar.",
  "solicitante": "Ana",
  "status": "em_andamento",
  "prioridade": "alta"
}
```

Resultado observado: HTTP 200. Os dados foram atualizados e o ID original permaneceu igual a `1`.

## Conclusão

Os testes realizados pela Swagger UI apresentaram os códigos HTTP esperados. O cadastro, a listagem, a consulta, a atualização e a exclusão funcionaram corretamente nos cenários testados. 
Também foram verificadas as respostas para operações com chamados inexistentes.
