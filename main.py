from flask import Flask

app = Flask(__name__)

def gerar_senha(tamanho):
    pass

@app.route("/")
def inicio():
    return "Password Generator API funcionando!"

if __name__ == "__main__":
    app.run(debug=True)