# Testes — Semana 04

**Estudante:** Onofre Simiao de Araujo

## Ambiente

Realizei os testes no dia 18/12/2026, no Windows, utilizando o Swagger UI (`http://localhost:5000/apidocs/`). Instalei as dependências com `uv sync --locked` e inicializei o banco com `uv run flask --app app init-db`. Também conferi a documentação da API, que apresentou as seis operações no formato Swagger 2.0.

## Resultados

Utilizei os IDs retornados pela API durante os cadastros. O chamado da Ana recebeu o ID 1 e o do Carlos recebeu o ID 2.

| Nº | Operação / cenário | Esperado | Observado | Resultado |
|---|---|---|---|---|
| 01 | GET /chamados, banco vazio | 200, [] | 200, [] | Aprovado |
| 02 | POST /chamados, Ana | 201, ID automático, status aberto | 201, ID 1, aberto, dados corretos | Aprovado |
| 03 | POST /chamados, Carlos | 201, ID distinto, status aberto | 201, ID 2, aberto, dados corretos | Aprovado |
| 04 | GET /chamados | 200, ambos os registros | 200, IDs 1 e 2, dados corretos | Aprovado |
| 05 | Reiniciar API e GET /chamados | 200, registros preservados | 200, IDs 1 e 2 preservados | Aprovado |
| 06 | GET /chamados/1 | 200, dados de Ana | 200, dados originais corretos | Aprovado |
| 07 | PUT /chamados/1 | 200, mesmo ID, dados atualizados | 200, ID 1, novos dados corretos | Aprovado |
| 08 | Reiniciar API e GET /chamados/1 | 200, atualização preservada | 200, dados atualizados e ID 1 | Aprovado |
| 09 | GET /chamados/2 | 200, Carlos inalterado | 200, dados originais preservados | Aprovado |
| 10 | DELETE /chamados/1 | 204, sem corpo | 204, sem corpo | Aprovado |
| 11 | Reiniciar API e GET /chamados/1 | 404, mensagem JSON | 404, Chamado não encontrado | Aprovado |
| 12 | GET /chamados | 200, somente Carlos inalterado | 200, somente ID 2, dados originais | Aprovado |
| 13 | GET /chamados/222 | 404, mensagem JSON | 404, Chamado não encontrado | Aprovado |
| 14 | PUT /chamados/232 | 404, mensagem JSON | 404, Chamado não encontrado | Aprovado |
| 15 | DELETE /chamados/32 | 404, mensagem JSON | 404, Chamado não encontrado | Aprovado |
| 16 | POST sem descricao | 400, mensagem JSON | 400, Dados inválidos ou campos obrigatórios ausentes | Aprovado |
| 17 | PUT /chamados/2 sem status | 400, mensagem JSON | 400, Dados inválidos ou campos obrigatórios ausentes | Aprovado |
| 18 | Executar init-db novamente, reiniciar e GET /chamados | 200, Carlos preservado | 200, somente ID 2, dados originais | Aprovado |

## Dados utilizados

### Cadastro de Ana (teste 02)

```json
{"titulo":"Impressora sem conexão","descricao":"A impressora do laboratório não aparece na rede.","solicitante":"Ana","prioridade":"media"}
```

### Cadastro de Carlos (teste 03)

```json
{"titulo":"Computador não liga","descricao":"O computador da recepção não está ligando.","solicitante":"Carlos","prioridade":"alta"}
```

### Atualização de Ana (teste 07)

```json
{"titulo":"Impressora voltou a funcionar","descricao":"O cabo de rede foi substituído e a impressora voltou a conectar.","solicitante":"Ana","prioridade":"alta","status":"em_andamento"}
```

### Cadastro inválido (teste 16)

```json
{"titulo":"Teste de validação","solicitante":"Pedro","prioridade":"alta"}
```

### Atualização inválida (teste 17)

```json
{"titulo":"Computador reparado","descricao":"Fonte de alimentação substituída.","solicitante":"Carlos","prioridade":"alta"}
```

## Persistência

Após cadastrar os chamados, encerrei e iniciei novamente a API. Consultei os registros e verifiquei que os dados continuavam no banco.

Repeti esse procedimento depois de atualizar o chamado da Ana e confirmei que as alterações foram mantidas. Após excluir o mesmo chamado, reiniciei a API e recebi o código 404 ao consultar seu ID.

Também executei novamente o comando `uv run flask --app app init-db` e verifiquei que o chamado do Carlos continuava cadastrado, sem alterações.

Para iniciar a API, utilizei:

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

## Conclusão

Realizei 18 testes manuais e todos apresentaram os resultados esperados. Consegui cadastrar, listar, consultar, atualizar e excluir chamados utilizando o SQLite.

Verifiquei que os dados permaneceram no banco após reiniciar a API e que a atualização e a exclusão de um chamado não afetaram os demais. Também testei IDs inexistentes e requisições com campos obrigatórios ausentes, recebendo as mensagens de erro esperadas.

Por fim, confirmei que inicializar novamente o banco não apagou os registros existentes.
