from flask import Flask, jsonify, request

app = Flask(__name__)

livros = [
    {"id": 1, "titulo": "Dom Casmurro", "autor": "Machado de Assis"},
    {"id": 2, "titulo": "O Cortiço", "autor": "Aluisio Azevedo"},
    {"id": 3, "titulo": "A Biblia Sagrada", "autor": "Varios autores"},
]


@app.get("/api/livros")
def listar_livros():
    return jsonify(livros), 200


@app.get("/api/livros/<int:id>")
def consultar_livro(id):
    for livro in livros:
        if livro["id"] == id:
            return jsonify(livro), 200

    return jsonify({"erro": "Livro não encontrado"}), 404


@app.post("/api/livros")
def cadastrar_livro():
    dados = request.get_json()

    if not dados or not dados.get("titulo"):
        return jsonify({"erro": "Título obrigatório"}), 400

    novo = {
        "id": max(l["id"] for l in livros) + 1,
        "titulo": dados["titulo"],
        "autor": dados.get("autor", "Não informado"),
    }
    livros.append(novo)
    return jsonify(novo), 201


@app.delete("/api/livros/<int:id>")
def deletar_livro(id):
    for livro in livros:
        if livro["id"] == id:
            livros.remove(livro)
            return "", 204
    return jsonify({"erro": "Livro nao encontrado"}), 404


if __name__ == "__main__":
    app.run(debug=True)
