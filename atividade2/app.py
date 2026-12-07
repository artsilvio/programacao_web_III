"""
UESB/UAB
Programação Web III - Atividade 2 - Meu primeiro servidor Flask (GET e POST)

"""

import re
from datetime import datetime

from flask import Flask, render_template, request

app = Flask(__name__)

# Serviços do Hotel Pet exibidos na página (a lista é percorrida por um laço no template)
SERVICOS = [
    "Hospedagem para cães e gatos",
    "Banho e tosa",
    "Creche",
    "Passeio diário",
    "Consulta veterinária",
    "Sala individual para animais grandes ou agressivos",
]

# Formato simples de e-mail: email@email.com (sem espaços)
PADRAO_EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[A-Za-z]{2,}$")


def dados_da_pagina_inicial(nome="Visitante", erros=None, form=None):
    """Monta as variáveis usadas pelo template index.html."""
    return {
        "nome": nome,
        "data_hora": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
        "servicos": SERVICOS,
        "erros": erros or [],
        "form": form or {},
    }


# Parte B - Parâmetros GET


@app.route("/", methods=["GET"])
def index():
    # Lê ?nome= da URL; se não vier (ou vier vazio), usa "Visitante"
    nome = request.args.get("nome", "").strip() or "Visitante"
    return render_template("index.html", **dados_da_pagina_inicial(nome=nome))


# Parte C - Formulário POST


@app.route("/contato", methods=["GET", "POST"])
def contato():
    # Confirma que a requisição utiliza POST.
    # Quem acessa /contato direto pelo navegador (GET) recebe uma página explicativa,
    # com status 405, em vez de um erro do Python.
    if request.method != "POST":
        return render_template("metodo_invalido.html", metodo=request.method), 405

    # request.form contém os campos enviados no corpo da requisição POST
    nome = request.form.get("nome", "").strip()
    email = request.form.get("email", "").strip()
    mensagem = request.form.get("mensagem", "").strip()

    erros = []
    if not nome:
        erros.append("O campo nome é obrigatório.")
    if not email:
        erros.append("O campo e-mail é obrigatório.")
    elif not PADRAO_EMAIL.match(email):
        erros.append("Informe um e-mail em formato válido (ex.: ana@exemplo.com).")
    if not mensagem:
        erros.append("O campo mensagem é obrigatório.")

    if erros:
        # Dados ausentes ou inválidos: volta ao formulário com as mensagens (status 400)
        form = {"nome": nome, "email": email, "mensagem": mensagem}
        return (
            render_template(
                "index.html", **dados_da_pagina_inicial(erros=erros, form=form)
            ),
            400,
        )

    # Dados válidos: exibe a confirmação (o Jinja2 escapa a saída automaticamente)
    return (
        render_template("contato_ok.html", nome=nome, email=email, mensagem=mensagem),
        200,
    )


# Qualquer outro método não permitido (PUT, DELETE...) também recebe uma página amigável
@app.errorhandler(405)
def metodo_nao_permitido(erro):
    return render_template("metodo_invalido.html", metodo=request.method), 405


if __name__ == "__main__":
    app.run(debug=True)
