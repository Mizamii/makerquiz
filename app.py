# app.py - VERSÃO SIMPLIFICADA E CORRIGIDA
from flask import Flask, render_template, request, jsonify
import os
import json
from datetime import datetime

app = Flask(__name__)

# Configuração - Usar JSON file como fallback se MySQL não estiver disponível
USE_MYSQL = False  # Mudar para True quando MySQL estiver configurado
SCORES_FILE = 'scores.json'

def init_scores_file():
    """Inicializa o arquivo de scores se não existir"""
    if not os.path.exists(SCORES_FILE):
        with open(SCORES_FILE, 'w', encoding='utf-8') as f:
            json.dump([], f)

def load_scores():
    """Carrega scores do arquivo JSON"""
    try:
        with open(SCORES_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return []

def save_score(score_data):
    """Salva um novo score no arquivo JSON"""
    scores = load_scores()
    score_data['id'] = len(scores) + 1
    score_data['created_at'] = datetime.now().isoformat()
    scores.append(score_data)
    
    with open(SCORES_FILE, 'w', encoding='utf-8') as f:
        json.dump(scores, f, ensure_ascii=False, indent=2)

# Inicializar arquivo de scores
init_scores_file()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/podium')
def podium():
    return render_template('podio.html')

@app.route('/api/scores', methods=['GET', 'POST'])
def handle_scores():
    try:
        if request.method == 'GET':
            scores = load_scores()
            # Ordenar por score (maior primeiro) e tempo (menor primeiro)
            scores.sort(key=lambda x: (-x['score'], x['time_taken']))
            return jsonify(scores)
        
        elif request.method == 'POST':
            data = request.json
            
            # Validações básicas
            required_fields = ['name', 'email', 'score', 'time_taken']
            for field in required_fields:
                if not data.get(field):
                    return jsonify({'success': False, 'error': f'Campo {field} é obrigatório'}), 400
            
            # Salvar score
            save_score({
                'name': data['name'],
                'email': data['email'],
                'score': data['score'],
                'time_taken': data['time_taken'],
                'difficulty': data.get('difficulty', 'easy'),
                'team': data.get('team', 'cat')
            })
            
            return jsonify({'success': True, 'message': 'Pontuação salva com sucesso!'})
            
    except Exception as e:
        print(f"Erro: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/health')
def health_check():
    return jsonify({'status': 'healthy', 'database': 'json_file'})

if __name__ == '__main__':
    print("🚀 Iniciando Quiz Amigo Animal...")
    print("📊 Sistema de pontuação: Arquivo JSON")
    print("🌐 Servidor rodando em: http://localhost:5000")
    
    app.run(
        debug=True,
        host='0.0.0.0',
        port=5000
    )