from flask import Flask, jsonify, request
import json
import os

app = Flask(__name__)
ARQUIVO_JSON = 'veiculos.json'

# Função para ler os dados do arquivo
def ler_dados():
    if not os.path.exists(ARQUIVO_JSON):
        return []
    with open(ARQUIVO_JSON, 'r', encoding='utf-8') as f:
        return json.load(f)

# Função para salvar os dados no arquivo
def salvar_dados(dados):
    with open(ARQUIVO_JSON, 'w', encoding='utf-8') as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)

# 1. READ (Listar) - GET
@app.route('/veiculos', methods=['GET'])
def listar():
    return jsonify(ler_dados()), 200

# 2. CREATE (Cadastrar) - POST
@app.route('/veiculos', methods=['POST'])
def cadastrar():
    dados = ler_dados()
    novo_veiculo = request.get_json()
    novo_veiculo['id'] = len(dados) + 1 if dados else 1
    dados.append(novo_veiculo)
    salvar_dados(dados)
    return jsonify(novo_veiculo), 201

# 3. UPDATE (Atualizar) - PUT
@app.route('/veiculos/<int:id>', methods=['PUT'])
def atualizar(id):
    dados = ler_dados()
    atualizacao = request.get_json()
    for veiculo in dados:
        if veiculo['id'] == id:
            veiculo.update(atualizacao)
            salvar_dados(dados)
            return jsonify(veiculo), 200
    return jsonify({"erro": "Veículo não encontrado"}), 404

# 4. DELETE (Excluir) - DELETE
@app.route('/veiculos/<int:id>', methods=['DELETE'])
def excluir(id):
    dados = ler_dados()
    novos_dados = [v for v in dados if v['id'] != id]
    if len(dados) == len(novos_dados):
        return jsonify({"erro": "Veículo não encontrado"}), 404
    salvar_dados(novos_dados)
    return jsonify({"mensagem": "Veículo removido"}), 200

if __name__ == '__main__':
    app.run(debug=True)