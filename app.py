from flask import Flask, render_template, request

app = Flask(__name__)

senha_correta = "A Isabela é a mulher mais linda do planeta Terra e eu vou comprar cookies pra ela"

@app.route("/", methods=["GET", "POST"])
def home():
    mensagem = ""
    mostrar_imagem = False
    acertou = False

    if request.method == "POST":
        senha = request.form["senha"]

        if senha == senha_correta:
            mensagem = "ACERTOU 😍 AGORA COMPRA OS COOKIES 🍪"
            mostrar_imagem = True
            acertou = True
        else:
            mensagem = "ERROU 😡 TENTA DE NOVO"

    return render_template("index.html", mensagem=mensagem, mostrar_imagem=mostrar_imagem, acertou=acertou)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)