from flask import Flask, jsonify, request

app = Flask(__name__)

chamados = {}
proximo_id = 1


@app.get("/")
def inicio():
    return jsonify({"mensagem": "API de chamados em funcionamento"})


@app.post("/chamados")
def cadastrar_chamado():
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
    return jsonify(list(chamados.values())), 200


@app.get("/chamados/<int:id>")
def consultar_chamado(id):
    chamado = chamados.get(id)

    if chamado is None:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404

    return jsonify(chamado), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
