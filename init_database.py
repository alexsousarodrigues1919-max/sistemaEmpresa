#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sistema Empresarial - Inicializador de Banco de Dados
Cria e popula o banco de dados SQLite3 com dados de exemplo
"""

import sqlite3
import os
from datetime import datetime, timedelta
import random

# Nome do banco de dados
DB_NAME = 'sistema_empresarial.db'

def criar_conexao():
    """Cria conexão com o banco de dados"""
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def executar_script_sql():
    """Executa o script SQL de criação do banco"""
    conn = criar_conexao()
    cursor = conn.cursor()
    
    print("📦 Criando estrutura do banco de dados...")
    
    with open('database.sql', 'r', encoding='utf-8') as f:
        sql_script = f.read()
        
    # Executar cada comando SQL separadamente
    comandos = sql_script.split(';')
    for comando in comandos:
        comando = comando.strip()
        if comando and not comando.startswith('--'):
            try:
                cursor.execute(comando)
            except sqlite3.Error as e:
                if 'already exists' not in str(e):
                    print(f"Erro: {e}")
    
    conn.commit()
    conn.close()
    print("✅ Estrutura criada com sucesso!")

def popular_dados_exemplo():
    """Popula o banco com dados de exemplo"""
    conn = criar_conexao()
    cursor = conn.cursor()
    
    print("\n📝 Inserindo dados de exemplo...")
    
    # Clientes de exemplo
    clientes_exemplo = [
        ('João Pedro Santos', '1985-03-15', 'Masculino', 'Casado', '123.456.789-00', '12.345.678-9', None, 'Advogado', 
         '11987654321', '11976543210', '11987654321', 'joao@email.com', '01234-567', 'Rua das Flores', '100', 
         'Apto 10', 'Centro', 'São Paulo', 'SP', 'Brasil', 'Indicação', 'VIP', 'ativo', 'Cliente desde 2024'),
        
        ('Maria Silva Costa', '1990-07-22', 'Feminino', 'Solteira', '234.567.890-11', '23.456.789-0', None, 'Médica',
         '11998765432', None, '11998765432', 'maria@email.com', '02345-678', 'Av. Paulista', '1500', 
         None, 'Bela Vista', 'São Paulo', 'SP', 'Brasil', 'Google', 'Premium', 'ativo', 'Atendimento especial'),
        
        ('Carlos Eduardo Souza', '1978-11-10', 'Masculino', 'Casado', '345.678.901-22', '34.567.890-1', None, 'Empresário',
         '11987654322', '11976543211', '11987654322', 'carlos@email.com', '03456-789', 'Rua Augusta', '200',
         'Sala 5', 'Consolação', 'São Paulo', 'SP', 'Brasil', 'Redes Sociais', 'VIP', 'ativo', None),
        
        ('Ana Paula Oliveira', '1995-05-18', 'Feminino', 'Solteira', '456.789.012-33', '45.678.901-2', None, 'Designer',
         '11998765433', None, '11998765433', 'ana@email.com', '04567-890', 'Rua Oscar Freire', '300',
         None, 'Jardins', 'São Paulo', 'SP', 'Brasil', 'Indicação', 'Regular', 'ativo', 'Cliente novo'),
        
        ('Roberto Alves Lima', '1982-09-30', 'Masculino', 'Divorciado', '567.890.123-44', '56.789.012-3', None, 'Engenheiro',
         '11987654323', None, '11987654323', 'roberto@email.com', '05678-901', 'Av. Faria Lima', '1000',
         'Cj 12', 'Itaim Bibi', 'São Paulo', 'SP', 'Brasil', 'Site', 'Premium', 'ativo', None)
    ]
    
    print("  Inserindo clientes...")
    for cliente in clientes_exemplo:
        cursor.execute('''
            INSERT INTO clientes (nome, data_nascimento, sexo, estado_civil, cpf, rg, cnpj, profissao,
                                telefone, telefone2, whatsapp, email, cep, rua, numero, complemento,
                                bairro, cidade, estado, pais, origem, categoria, status, observacoes)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', cliente)
    
    # Movimentos de clientes (débitos/créditos)
    print("  Inserindo movimentos de clientes...")
    hoje = datetime.now()
    for cliente_id in range(1, 6):
        for i in range(3):
            data = (hoje - timedelta(days=random.randint(1, 30))).strftime('%Y-%m-%d')
            valor = round(random.uniform(50, 500), 2)
            tipo = random.choice(['debito', 'debito', 'credito'])
            status = random.choice(['pendente', 'pago'])
            descricoes = ['Serviço realizado', 'Consulta', 'Procedimento especial', 'Atendimento']
            
            cursor.execute('''
                INSERT INTO movimentos_clientes (cliente_id, tipo, valor, data, descricao, status)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (cliente_id, tipo, valor, data, random.choice(descricoes), status))
    
    # Pagamentos de clientes
    print("  Inserindo pagamentos...")
    for cliente_id in range(1, 6):
        for i in range(2):
            data = (hoje - timedelta(days=random.randint(1, 20))).strftime('%Y-%m-%d')
            valor = round(random.uniform(100, 400), 2)
            forma = random.choice(['Dinheiro', 'PIX', 'Cartão Débito', 'Cartão Crédito'])
            
            cursor.execute('''
                INSERT INTO pagamentos_clientes (cliente_id, valor, forma_pagamento, data, observacoes)
                VALUES (?, ?, ?, ?, ?)
            ''', (cliente_id, valor, forma, data, 'Pagamento recebido'))
    
    # Atendimentos
    print("  Inserindo atendimentos...")
    servicos = ['Consulta', 'Avaliação', 'Procedimento', 'Retorno', 'Atendimento Especial']
    status_atend = ['agendado', 'confirmado', 'concluido']
    
    for i in range(10):
        cliente_id = random.randint(1, 5)
        cursor.execute('SELECT nome, telefone FROM clientes WHERE id = ?', (cliente_id,))
        cliente = cursor.fetchone()
        
        data = (hoje + timedelta(days=random.randint(-5, 10))).strftime('%Y-%m-%d')
        hora = f"{random.randint(8, 17)}:{random.choice(['00', '30'])}"
        
        cursor.execute('''
            INSERT INTO atendimentos (cliente_id, cliente_nome, cliente_telefone, data, hora, servico, status, observacoes)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (cliente_id, cliente[0], cliente[1], data, hora, random.choice(servicos), 
              random.choice(status_atend), 'Atendimento agendado'))
    
    # Movimentos de caixa
    print("  Inserindo movimentos de caixa...")
    categorias_entrada = ['Venda', 'Serviço', 'Pagamento Cliente']
    categorias_saida = ['Compra', 'Aluguel', 'Salário', 'Conta Luz', 'Internet']
    formas_pagamento = ['Dinheiro', 'PIX', 'Cartão Débito', 'Cartão Crédito', 'Transferência']
    
    for i in range(20):
        tipo = random.choice(['entrada', 'entrada', 'saida'])
        categoria = random.choice(categorias_entrada if tipo == 'entrada' else categorias_saida)
        valor = round(random.uniform(100, 1000), 2)
        data = (hoje - timedelta(days=random.randint(1, 30))).strftime('%Y-%m-%d')
        
        cursor.execute('''
            INSERT INTO caixa (tipo, valor, data, categoria, forma_pagamento, descricao, observacoes)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (tipo, valor, data, categoria, random.choice(formas_pagamento),
              f'{categoria} - {data}', None))
    
    # Despesas
    print("  Inserindo despesas...")
    categorias_desp = ['Aluguel', 'Água', 'Luz', 'Internet', 'Telefone', 'Salário', 'Impostos']
    status_desp = ['pendente', 'paga', 'paga']
    
    for i in range(15):
        categoria = random.choice(categorias_desp)
        valor = round(random.uniform(200, 2000), 2)
        vencimento = (hoje + timedelta(days=random.randint(-10, 20))).strftime('%Y-%m-%d')
        status = random.choice(status_desp)
        
        cursor.execute('''
            INSERT INTO despesas (descricao, categoria, valor, data_vencimento, status, forma_pagamento, fornecedor)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (f'{categoria} - {vencimento}', categoria, valor, vencimento, status,
              random.choice(formas_pagamento) if status == 'paga' else None,
              f'Fornecedor {categoria}'))
    
    conn.commit()
    conn.close()
    print("✅ Dados de exemplo inseridos com sucesso!")

def exibir_estatisticas():
    """Exibe estatísticas do banco de dados"""
    conn = criar_conexao()
    cursor = conn.cursor()
    
    print("\n📊 ESTATÍSTICAS DO BANCO DE DADOS")
    print("=" * 50)
    
    # Total de registros por tabela
    tabelas = ['clientes', 'movimentos_clientes', 'pagamentos_clientes', 
               'atendimentos', 'caixa', 'despesas']
    
    for tabela in tabelas:
        cursor.execute(f'SELECT COUNT(*) FROM {tabela}')
        total = cursor.fetchone()[0]
        print(f"  {tabela.capitalize().replace('_', ' ')}: {total} registros")
    
    # Resumo financeiro
    print("\n💰 RESUMO FINANCEIRO")
    print("-" * 50)
    cursor.execute('SELECT * FROM v_resumo_financeiro')
    resumo = cursor.fetchone()
    if resumo:
        print(f"  Total Entradas: R$ {resumo[0]:,.2f}")
        print(f"  Total Saídas: R$ {resumo[1]:,.2f}")
        print(f"  Despesas Pagas: R$ {resumo[2]:,.2f}")
        print(f"  Despesas Pendentes: R$ {resumo[3]:,.2f}")
        print(f"  Saldo em Caixa: R$ {resumo[4]:,.2f}")
    
    conn.close()
    print("\n" + "=" * 50)

def main():
    """Função principal"""
    print("\n" + "=" * 50)
    print("   SISTEMA EMPRESARIAL - INICIALIZADOR")
    print("=" * 50)
    
    # Verificar se o banco já existe
    if os.path.exists(DB_NAME):
        resposta = input(f"\n⚠️  O arquivo '{DB_NAME}' já existe. Deseja recriá-lo? (s/n): ")
        if resposta.lower() != 's':
            print("❌ Operação cancelada.")
            return
        os.remove(DB_NAME)
        print(f"🗑️  Arquivo '{DB_NAME}' removido.")
    
    try:
        # Executar script SQL
        executar_script_sql()
        
        # Popular com dados de exemplo
        popular_dados_exemplo()
        
        # Exibir estatísticas
        exibir_estatisticas()
        
        print(f"\n✅ Banco de dados '{DB_NAME}' criado com sucesso!")
        print(f"📁 Localização: {os.path.abspath(DB_NAME)}")
        print("\n💡 Para conectar ao banco, use:")
        print(f"   sqlite3 {DB_NAME}")
        
    except Exception as e:
        print(f"\n❌ Erro ao criar banco de dados: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    main()
