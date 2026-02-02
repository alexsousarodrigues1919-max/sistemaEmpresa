#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sistema Empresarial - API REST
API completa para conectar frontend ao banco SQLite3
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
from datetime import datetime, timedelta
import hashlib
import jwt
import os
from functools import wraps

app = Flask(__name__)
CORS(app)

# Configurações
app.config['SECRET_KEY'] = 'seu-secret-key-aqui-mude-em-producao'
app.config['DATABASE'] = 'sistema_empresarial.db'

# ==================== UTILIDADES ====================

def get_db():
    """Conecta ao banco de dados"""
    conn = sqlite3.connect(app.config['DATABASE'])
    conn.row_factory = sqlite3.Row
    return conn

def query_db(query, args=(), one=False):
    """Executa query e retorna resultados"""
    db = get_db()
    cur = db.execute(query, args)
    rv = cur.fetchall()
    db.commit()
    db.close()
    return (rv[0] if rv else None) if one else rv

def row_to_dict(row):
    """Converte Row em dict"""
    if row is None:
        return None
    return dict(zip(row.keys(), row))

def rows_to_list(rows):
    """Converte lista de Rows em lista de dicts"""
    return [row_to_dict(row) for row in rows]

def hash_password(password):
    """Hash de senha"""
    return hashlib.sha256(password.encode()).hexdigest()

def generate_token(user_id, email):
    """Gera JWT token"""
    payload = {
        'user_id': user_id,
        'email': email,
        'exp': datetime.utcnow() + timedelta(hours=24)
    }
    return jwt.encode(payload, app.config['SECRET_KEY'], algorithm='HS256')

def token_required(f):
    """Decorator para rotas que precisam autenticação"""
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization')
        
        if not token:
            return jsonify({'error': 'Token não fornecido'}), 401
        
        try:
            if token.startswith('Bearer '):
                token = token[7:]
            data = jwt.decode(token, app.config['SECRET_KEY'], algorithms=['HS256'])
            request.user_id = data['user_id']
            request.user_email = data['email']
        except:
            return jsonify({'error': 'Token inválido'}), 401
        
        return f(*args, **kwargs)
    
    return decorated

# ==================== ROTAS DE AUTENTICAÇÃO ====================

@app.route('/api/auth/register', methods=['POST'])
def register():
    """Registrar novo usuário"""
    try:
        data = request.json
        nome = data.get('nome')
        email = data.get('email')
        senha = data.get('senha')
        telefone = data.get('telefone')
        
        if not all([nome, email, senha]):
            return jsonify({'error': 'Dados incompletos'}), 400
        
        # Verificar se email já existe
        existing = query_db('SELECT id FROM usuarios WHERE email = ?', [email], one=True)
        if existing:
            return jsonify({'error': 'Email já cadastrado'}), 400
        
        # Inserir usuário
        senha_hash = hash_password(senha)
        db = get_db()
        cursor = db.cursor()
        cursor.execute('''
            INSERT INTO usuarios (nome, email, senha, telefone)
            VALUES (?, ?, ?, ?)
        ''', (nome, email, senha_hash, telefone))
        db.commit()
        user_id = cursor.lastrowid
        db.close()
        
        # Gerar token
        token = generate_token(user_id, email)
        
        return jsonify({
            'success': True,
            'token': token,
            'user': {'id': user_id, 'nome': nome, 'email': email}
        }), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/auth/login', methods=['POST'])
def login():
    """Login de usuário"""
    try:
        data = request.json
        email = data.get('email')
        senha = data.get('senha')
        
        if not all([email, senha]):
            return jsonify({'error': 'Dados incompletos'}), 400
        
        # Buscar usuário
        senha_hash = hash_password(senha)
        user = query_db('''
            SELECT id, nome, email, telefone
            FROM usuarios
            WHERE email = ? AND senha = ?
        ''', [email, senha_hash], one=True)
        
        if not user:
            return jsonify({'error': 'Email ou senha incorretos'}), 401
        
        user_dict = row_to_dict(user)
        token = generate_token(user_dict['id'], user_dict['email'])
        
        return jsonify({
            'success': True,
            'token': token,
            'user': user_dict
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== ROTAS DE CLIENTES ====================

@app.route('/api/clientes', methods=['GET'])
@token_required
def get_clientes():
    """Listar todos os clientes"""
    try:
        clientes = query_db('SELECT * FROM clientes ORDER BY nome')
        return jsonify(rows_to_list(clientes))
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/clientes/<int:id>', methods=['GET'])
@token_required
def get_cliente(id):
    """Buscar cliente por ID"""
    try:
        cliente = query_db('SELECT * FROM clientes WHERE id = ?', [id], one=True)
        if not cliente:
            return jsonify({'error': 'Cliente não encontrado'}), 404
        return jsonify(row_to_dict(cliente))
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/clientes', methods=['POST'])
@token_required
def create_cliente():
    """Criar novo cliente"""
    try:
        data = request.json
        
        db = get_db()
        cursor = db.cursor()
        cursor.execute('''
            INSERT INTO clientes (
                nome, data_nascimento, sexo, estado_civil, cpf, rg, cnpj, profissao,
                telefone, telefone2, whatsapp, email, cep, rua, numero, complemento,
                bairro, cidade, estado, pais, origem, categoria, status, observacoes
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            data.get('nome'), data.get('data_nascimento'), data.get('sexo'), 
            data.get('estado_civil'), data.get('cpf'), data.get('rg'), data.get('cnpj'),
            data.get('profissao'), data.get('telefone'), data.get('telefone2'),
            data.get('whatsapp'), data.get('email'), data.get('cep'), data.get('rua'),
            data.get('numero'), data.get('complemento'), data.get('bairro'),
            data.get('cidade'), data.get('estado'), data.get('pais'),
            data.get('origem'), data.get('categoria'), data.get('status', 'ativo'),
            data.get('observacoes')
        ))
        db.commit()
        cliente_id = cursor.lastrowid
        db.close()
        
        return jsonify({'success': True, 'id': cliente_id}), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/clientes/<int:id>', methods=['PUT'])
@token_required
def update_cliente(id):
    """Atualizar cliente"""
    try:
        data = request.json
        
        db = get_db()
        db.execute('''
            UPDATE clientes SET
                nome=?, data_nascimento=?, sexo=?, estado_civil=?, cpf=?, rg=?, cnpj=?,
                profissao=?, telefone=?, telefone2=?, whatsapp=?, email=?, cep=?, rua=?,
                numero=?, complemento=?, bairro=?, cidade=?, estado=?, pais=?, origem=?,
                categoria=?, status=?, observacoes=?
            WHERE id=?
        ''', (
            data.get('nome'), data.get('data_nascimento'), data.get('sexo'),
            data.get('estado_civil'), data.get('cpf'), data.get('rg'), data.get('cnpj'),
            data.get('profissao'), data.get('telefone'), data.get('telefone2'),
            data.get('whatsapp'), data.get('email'), data.get('cep'), data.get('rua'),
            data.get('numero'), data.get('complemento'), data.get('bairro'),
            data.get('cidade'), data.get('estado'), data.get('pais'),
            data.get('origem'), data.get('categoria'), data.get('status'),
            data.get('observacoes'), id
        ))
        db.commit()
        db.close()
        
        return jsonify({'success': True})
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/clientes/<int:id>', methods=['DELETE'])
@token_required
def delete_cliente(id):
    """Deletar cliente"""
    try:
        db = get_db()
        db.execute('DELETE FROM clientes WHERE id = ?', [id])
        db.commit()
        db.close()
        
        return jsonify({'success': True})
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== ROTAS DE ATENDIMENTOS ====================

@app.route('/api/atendimentos', methods=['GET'])
@token_required
def get_atendimentos():
    """Listar atendimentos"""
    try:
        atendimentos = query_db('SELECT * FROM atendimentos ORDER BY data DESC, hora DESC')
        return jsonify(rows_to_list(atendimentos))
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/atendimentos', methods=['POST'])
@token_required
def create_atendimento():
    """Criar atendimento"""
    try:
        data = request.json
        
        db = get_db()
        cursor = db.cursor()
        cursor.execute('''
            INSERT INTO atendimentos (
                cliente_id, cliente_nome, cliente_telefone, data, hora, 
                servico, status, observacoes
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            data.get('cliente_id'), data.get('cliente_nome'), data.get('cliente_telefone'),
            data.get('data'), data.get('hora'), data.get('servico'),
            data.get('status', 'agendado'), data.get('observacoes')
        ))
        db.commit()
        atendimento_id = cursor.lastrowid
        db.close()
        
        return jsonify({'success': True, 'id': atendimento_id}), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== ROTAS DE CAIXA ====================

@app.route('/api/caixa', methods=['GET'])
@token_required
def get_caixa():
    """Listar movimentos de caixa"""
    try:
        movimentos = query_db('SELECT * FROM caixa ORDER BY data DESC')
        return jsonify(rows_to_list(movimentos))
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/caixa', methods=['POST'])
@token_required
def create_movimento_caixa():
    """Criar movimento de caixa"""
    try:
        data = request.json
        
        db = get_db()
        cursor = db.cursor()
        cursor.execute('''
            INSERT INTO caixa (
                tipo, valor, data, categoria, forma_pagamento, descricao, observacoes
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (
            data.get('tipo'), data.get('valor'), data.get('data'),
            data.get('categoria'), data.get('forma_pagamento'),
            data.get('descricao'), data.get('observacoes')
        ))
        db.commit()
        movimento_id = cursor.lastrowid
        db.close()
        
        return jsonify({'success': True, 'id': movimento_id}), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== ROTAS DE DESPESAS ====================

@app.route('/api/despesas', methods=['GET'])
@token_required
def get_despesas():
    """Listar despesas"""
    try:
        despesas = query_db('SELECT * FROM despesas ORDER BY data_vencimento')
        return jsonify(rows_to_list(despesas))
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/despesas', methods=['POST'])
@token_required
def create_despesa():
    """Criar despesa"""
    try:
        data = request.json
        
        db = get_db()
        cursor = db.cursor()
        cursor.execute('''
            INSERT INTO despesas (
                descricao, categoria, valor, data_vencimento, status,
                forma_pagamento, fornecedor, observacoes
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            data.get('descricao'), data.get('categoria'), data.get('valor'),
            data.get('data_vencimento'), data.get('status', 'pendente'),
            data.get('forma_pagamento'), data.get('fornecedor'),
            data.get('observacoes')
        ))
        db.commit()
        despesa_id = cursor.lastrowid
        db.close()
        
        return jsonify({'success': True, 'id': despesa_id}), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== ROTAS DE RELATÓRIOS ====================

@app.route('/api/relatorios/financeiro', methods=['GET'])
@token_required
def relatorio_financeiro():
    """Relatório financeiro"""
    try:
        resumo = query_db('SELECT * FROM v_resumo_financeiro', one=True)
        return jsonify(row_to_dict(resumo))
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/relatorios/saldo-clientes', methods=['GET'])
@token_required
def relatorio_saldo_clientes():
    """Saldo de clientes"""
    try:
        saldos = query_db('SELECT * FROM v_saldo_clientes ORDER BY saldo_devedor DESC')
        return jsonify(rows_to_list(saldos))
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== ROTA DE ESTATÍSTICAS ====================

@app.route('/api/estatisticas', methods=['GET'])
@token_required
def get_estatisticas():
    """Estatísticas gerais"""
    try:
        stats = {
            'total_clientes': query_db('SELECT COUNT(*) as count FROM clientes WHERE status="ativo"', one=True)[0],
            'total_atendimentos': query_db('SELECT COUNT(*) as count FROM atendimentos', one=True)[0],
            'total_despesas': query_db('SELECT COUNT(*) as count FROM despesas', one=True)[0],
            'atendimentos_hoje': query_db('SELECT COUNT(*) as count FROM atendimentos WHERE data=date("now")', one=True)[0]
        }
        
        resumo = query_db('SELECT * FROM v_resumo_financeiro', one=True)
        if resumo:
            stats.update(row_to_dict(resumo))
        
        return jsonify(stats)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== ROTA DE HEALTH CHECK ====================

@app.route('/api/health', methods=['GET'])
def health_check():
    """Verificar se API está funcionando"""
    return jsonify({
        'status': 'ok',
        'timestamp': datetime.now().isoformat(),
        'version': '1.0.0'
    })

# ==================== INICIALIZAÇÃO ====================

if __name__ == '__main__':
    print("\n" + "="*50)
    print("   SISTEMA EMPRESARIAL - API REST")
    print("="*50)
    print(f"\n🚀 API rodando em: http://localhost:5000")
    print(f"📊 Health Check: http://localhost:5000/api/health")
    print(f"📚 Documentação: Veja README-API.md")
    print("\n⚠️  ATENÇÃO: Configure SECRET_KEY em produção!")
    print("="*50 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
