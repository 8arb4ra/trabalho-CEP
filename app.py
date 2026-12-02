
from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route('/')
def inicio():
    return render_template('index.html')


@app.route('/buscarcep', methods=['POST'])
def buscarcep():

    cep = request.form.get('cep')

    url = f"https://viacep.com.br/ws/{cep}/json/"

    response = requests.get(url)
    dados = response.json()

    if dados.get('erro'):
        return render_template(
            'index.html',
            mensagem="CEP não encontrado!"
        )

    return render_template(
        'index.html',
        endereco=dados
    )


if __name__ == '__main__':
    app.run(debug=True)
