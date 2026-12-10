
from flask import Flask, render_template, request, redirect, url_for, session
from perguntas import perguntas, opcoes, respostas, categorias

app = Flask(__name__)
app.secret_key = "pensaai123"


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/quiz")
def quiz():
    return render_template(
        "quiz.html",
        categorias=categorias,
        resultado=False,
        pergunta=None
    )


@app.route("/iniciar_quiz", methods=["POST"])
def iniciar_quiz():

    session["nome"] = request.form["nome"]
    session["categoria"] = request.form["categoria"]
    session["numero"] = 0
    session["pontuacao"] = 0

    return redirect(url_for("responder"))


@app.route("/responder", methods=["GET", "POST"])
def responder():

    categoria = session["categoria"]
    numero = session["numero"]

    if request.method == "POST":

        palpite = request.form["palpite"]

        if palpite == respostas[categoria][numero]:
            session["pontuacao"] += 1

        session["numero"] += 1

        if session["numero"] == len(perguntas[categoria]):
            return redirect(url_for("resultado"))

        return redirect(url_for("responder"))

    return render_template(
        "quiz.html",
        resultado=False,
        categoria=categoria,
        pergunta=perguntas[categoria][numero],
        opcoes=opcoes[categoria][numero],
        numero_pergunta=numero + 1,
        total_perguntas=len(perguntas[categoria])
    )


@app.route("/resultado")
def resultado():

    categoria = session["categoria"]
    pontuacao = session["pontuacao"]
    total = len(perguntas[categoria])

    porcentagem = round((pontuacao / total) * 100, 2)

    return render_template(
        "quiz.html",
        resultado=True,
        nome=session["nome"],
        categoria=categoria,
        pontuacao=pontuacao,
        total_perguntas=total,
        porcentagem=porcentagem
    )


if __name__ == "__main__":
    app.run(debug=True)
