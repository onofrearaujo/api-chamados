from flask import Flask, jsonify, request
from flasgger import Swagger

app = Flask(__name__)

chamados = {}
proximo_id = 1

app.config["SWAGGER"] = {
    "title": "API de Chamados",
    "uiversion": 3,
    "specs": [
        {
            "endpoint": "apispec_1",
            "route": "/apispec_1.json",
            "rule_filter": lambda rule: True,
            "model_filter": lambda tag: True,
        }
    ],
    "headers": [],
    "specs_route": "/apidocs/",
}

swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados",
        "description": "Documentação da API de Chamados.",
        "version": "1.0.0",
    },
}

swagger = Swagger(app, template=swagger_template)


@app.get("/")
def inicio():
    """Página inicial da API.
    ---
    tags:
      - Início
    responses:
      200:
        description: API funcionando corretamente.
        examples:
          application/json:
            mensagem: API de chamados em funcionamento
    """
    return jsonify({
        "mensagem": "API de chamados em funcionamento"
    })


@app.post("/chamados")
def cadastrar_chamado():
    """Cadastra um novo chamado.
    ---
    tags:
      - Chamados
    consumes:
      - application/json
    produces:
      - application/json
    parameters:
      - in: body
        name: chamado
        required: true
        description: Dados necessários para cadastrar um chamado.
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - prioridade
          properties:
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora do laboratório não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
    responses:
      201:
        description: Chamado cadastrado com sucesso.
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora do laboratório não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
            status:
              type: string
              example: aberto
    """
    global proximo_id

    dados = request.get_json()

    chamado = {
        "id": proximo_id,
        "titulo": dados["titulo"],
        "descricao": dados["descricao"],
        "solicitante": dados["solicitante"],
        "prioridade": dados["prioridade"],
        "status": "aberto",
    }

    chamados[proximo_id] = chamado
    proximo_id += 1

    return jsonify(chamado), 201


@app.get("/chamados")
def listar_chamados():
    """Lista todos os chamados cadastrados.
    ---
    tags:
      - Chamados
    produces:
      - application/json
    responses:
      200:
        description: Lista de chamados. Retorna um array vazio quando não há registros.
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
                example: 1
              titulo:
                type: string
                example: Impressora sem conexão
              descricao:
                type: string
                example: A impressora do laboratório não aparece na rede.
              solicitante:
                type: string
                example: Ana
              prioridade:
                type: string
                example: media
              status:
                type: string
                example: aberto
    """
    return jsonify(list(chamados.values())), 200


@app.get("/chamados/<int:id>")
def consultar_chamado(id):
    """Consulta um chamado pelo seu ID.
    ---
    tags:
      - Chamados
    produces:
      - application/json
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: Número de identificação do chamado.
    responses:
      200:
        description: Chamado encontrado.
        schema:
          type: object
          properties:
            id:
              type: integer
            titulo:
              type: string
            descricao:
              type: string
            solicitante:
              type: string
            prioridade:
              type: string
            status:
              type: string
      404:
        description: Chamado não encontrado.
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    chamado = chamados.get(id)

    if chamado is None:
        return jsonify({
            "mensagem": "Chamado não encontrado"
        }), 404

    return jsonify(chamado), 200


@app.put("/chamados/<int:id>")
def atualizar_chamado(id):
    """Atualiza os dados editáveis de um chamado existente.
    ---
    tags:
      - Chamados
    consumes:
      - application/json
    produces:
      - application/json
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: Número de identificação do chamado que será atualizado.
      - in: body
        name: chamado
        required: true
        description: Novos dados do chamado. O ID não pode ser alterado.
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - status
            - prioridade
          properties:
            titulo:
              type: string
              example: Impressora voltou a funcionar
            descricao:
              type: string
              example: O cabo de rede foi substituído e a impressora voltou a conectar.
            solicitante:
              type: string
              example: Ana
            status:
              type: string
              example: em_andamento
            prioridade:
              type: string
              example: alta
    responses:
      200:
        description: Chamado atualizado. O ID original é preservado.
        schema:
          type: object
          properties:
            id:
              type: integer
            titulo:
              type: string
            descricao:
              type: string
            solicitante:
              type: string
            status:
              type: string
            prioridade:
              type: string
      404:
        description: Chamado não encontrado.
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    chamado = chamados.get(id)

    if chamado is None:
        return jsonify({
            "mensagem": "Chamado não encontrado"
        }), 404

    dados = request.get_json()

    chamado.update({
        "titulo": dados["titulo"],
        "descricao": dados["descricao"],
        "solicitante": dados["solicitante"],
        "status": dados["status"],
        "prioridade": dados["prioridade"],
    })

    return jsonify(chamado), 200


@app.delete("/chamados/<int:id>")
def excluir_chamado(id):
    """Exclui um chamado pelo seu ID.
    ---
    tags:
      - Chamados
    produces:
      - application/json
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: Número de identificação do chamado que será excluído.
    responses:
      204:
        description: Chamado excluído com sucesso. A resposta não possui corpo.
      404:
        description: Chamado não encontrado.
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    chamado = chamados.get(id)

    if chamado is None:
        return jsonify({
            "mensagem": "Chamado não encontrado"
        }), 404

    del chamados[id]

    return "", 204


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
