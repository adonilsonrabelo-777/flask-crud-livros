from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)
DATA_FILE = 'livros.json'

# Função auxiliar para carregar dados
def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, 'r') as f:
        return json.load(f)

# Função auxiliar para salvar dados
def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=4)

# Rota CREATE - cadastrar novo livro
@app.route('/livros', methods=['POST'])
def create_livro():
    data = load_data()
    novo_livro = request.get_json()
    novo_livro['id'] = len(data) + 1
    data.append(novo_livro)
    save_data(data)
    return jsonify(novo_livro), 201

# Rota READ - listar todos os livros
@app.route('/livros', methods=['GET'])
def get_livros():
    data = load_data()
    return jsonify(data)

# Rota UPDATE - atualizar livro por id
@app.route('/livros/<int:livro_id>', methods=['PUT'])
def update_livro(livro_id):
    data = load_data()
    for livro in data:
        if livro['id'] == livro_id:
            livro.update(request.get_json())
            save_data(data)
            return jsonify(livro)
    return jsonify({'error': 'Livro não encontrado'}), 404

# Rota DELETE - excluir livro por id
@app.route('/livros/<int:livro_id>', methods=['DELETE'])
def delete_livro(livro_id):
    data = load_data()
    for livro in data:
        if livro['id'] == livro_id:
            data.remove(livro)
            save_data(data)
            return jsonify({'message': 'Livro removido com sucesso'})
    return jsonify({'error': 'Livro não encontrado'}), 404

if __name__ == '__main__':
    app.run(debug=True)