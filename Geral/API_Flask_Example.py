from flask import Flask, jsonify

# Criando a application do flask
app = Flask(__name__)


# Criando rotas para a application com decorators
@app.route('/')
def homepage():
    return 'API rodando com sucesso'


# Criando uma rota que retorna um json
@app.route('/data')
def getData():
    data = {'message': 'Api requisitada com sucesso!'}

    return jsonify(data)


# Rodando a application
app.run(host='0.0.0.0')