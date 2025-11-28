from flask import Flask, jsonify, request

app = Flask(__name__)

produtos = [

    {
        'id': 1,
        'produto': 'notebook',
        'preco': 200
    },

    {
        'id': 2,
        'produto': 'teclado',
        'preco': 50
    },

    {
        'id': 3,
        'produto': 'mouse',
        'preco': 10
    },

    {
        'id': 4,
        'produto': 'monitor',
        'preco': 300
    }
]

@app.route('/produtos', methods=['GET'])
def exibir_produto():
    return jsonify(produtos)

@app.route('/produtos/<int:id>', methods=['GET'])
def consultar_id(id):
    for produto in produtos:
        if produto.get('id') == id:
            return jsonify(produto)
    
@app.route('/produtos', methods=['POST'])
def adicionar_produto():
    novo_produto = request.get_json()
    produtos.append(novo_produto)
    return jsonify(produtos)

@app.route('/produtos/<int:id>', methods=['PUT'])
def alterar_produto(id):
    atualizar_produtos = request.get_json()
    for indice,produto in enumerate(produtos):
        if produto.get('id') == id:
            produtos[indice].update(atualizar_produtos)
    return jsonify(produtos[indice])

@app.route('/produtos/<int:id>', methods=['DELETE'])
def deletar_produto(id):
    for indice,produto in enumerate(produtos):
        if produto.get('id') == id:
            del produtos[indice]
    return jsonify(produtos)

app.run(port=8080,host='localhost',debug=True)