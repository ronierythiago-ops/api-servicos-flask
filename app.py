from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)

ARQUIVO = 'servicos.json'

# Função para carregar dados
def carregar_dados():
    if not os.path.exists(ARQUIVO):
        return []
    with open(ARQUIVO, 'r') as f:
        return json.load(f)

# Função para salvar dados
def salvar_dados(dados):
    with open(ARQUIVO, 'w') as f:
        json.dump(dados, f, indent=4)

# CREATE - cadastrar serviço
@app.route('/servicos', methods=['POST'])
def criar_servico():
    dados = carregar_dados()
    novo = request.json

    novo['id'] = len(dados) + 1
    dados.append(novo)

    salvar_dados(dados)
    return jsonify(novo), 201

# READ - listar serviços
@app.route('/servicos', methods=['GET'])
def listar_servicos():
    dados = carregar_dados()
    return jsonify(dados)

# UPDATE - atualizar serviço
@app.route('/servicos/<int:id>', methods=['PUT'])
def atualizar_servico(id):
    dados = carregar_dados()

    for servico in dados:
        if servico['id'] == id:
            servico.update(request.json)
            salvar_dados(dados)
            return jsonify(servico)

    return jsonify({'erro': 'Serviço não encontrado'}), 404

# DELETE - excluir serviço
@app.route('/servicos/<int:id>', methods=['DELETE'])
def deletar_servico(id):
    dados = carregar_dados()

    novos_dados = [s for s in dados if s['id'] != id]

    if len(dados) == len(novos_dados):
        return jsonify({'erro': 'Serviço não encontrado'}), 404

    salvar_dados(novos_dados)
    return jsonify({'mensagem': 'Serviço removido com sucesso'})

if __name__ == '__main__':
    app.run(debug=True)