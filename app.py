from flask import Flask, request, jsoify, render_template, json
from main import ler_dados
from main import atualizar_nota
from main import criar_novo_usuario_e_nota
from main import deletar_usuario

app = Flask(__name__)

@app.route("/", methods=['GET','POST'])
def index():
    if request.method =='GET':
        return render_template('index.html')
    elif request.method=='POST':
        data = request.get_data()



if __name__ == "__main__":
    app.run()
