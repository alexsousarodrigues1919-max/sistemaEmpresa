-- ====================================
-- BANCO DE DADOS - SISTEMA EMPRESARIAL
-- ====================================

-- Tabela de Usuários
CREATE TABLE usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome VARCHAR(200) NOT NULL,
    email VARCHAR(200) UNIQUE NOT NULL,
    senha VARCHAR(255) NOT NULL,
    telefone VARCHAR(20),
    tipo_usuario VARCHAR(50) DEFAULT 'admin',
    status VARCHAR(20) DEFAULT 'ativo',
    data_criacao DATETIME DEFAULT CURRENT_TIMESTAMP,
    data_atualizacao DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Tabela de Perfil do Usuário
CREATE TABLE perfil_usuario (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario_id INTEGER NOT NULL,
    whatsapp VARCHAR(20),
    cargo VARCHAR(100),
    data_nascimento DATE,
    endereco TEXT,
    bio TEXT,
    data_atualizacao DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE
);

-- Tabela de Empresa
CREATE TABLE empresa (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome VARCHAR(200) NOT NULL,
    cnpj VARCHAR(20),
    responsavel VARCHAR(200),
    email VARCHAR(200),
    telefone VARCHAR(20),
    whatsapp VARCHAR(20),
    endereco TEXT,
    site VARCHAR(200),
    horario_funcionamento TEXT,
    informacoes_adicionais TEXT,
    data_criacao DATETIME DEFAULT CURRENT_TIMESTAMP,
    data_atualizacao DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Tabela de Clientes
CREATE TABLE clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome VARCHAR(200) NOT NULL,
    data_nascimento DATE,
    sexo VARCHAR(20),
    estado_civil VARCHAR(50),
    cpf VARCHAR(14),
    rg VARCHAR(20),
    cnpj VARCHAR(20),
    profissao VARCHAR(100),
    telefone VARCHAR(20),
    telefone2 VARCHAR(20),
    whatsapp VARCHAR(20),
    email VARCHAR(200),
    cep VARCHAR(10),
    rua VARCHAR(200),
    numero VARCHAR(10),
    complemento VARCHAR(100),
    bairro VARCHAR(100),
    cidade VARCHAR(100),
    estado VARCHAR(2),
    pais VARCHAR(100) DEFAULT 'Brasil',
    origem VARCHAR(100),
    categoria VARCHAR(100),
    status VARCHAR(50) DEFAULT 'ativo',
    observacoes TEXT,
    data_cadastro DATETIME DEFAULT CURRENT_TIMESTAMP,
    data_atualizacao DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Tabela de Movimentos de Clientes (Débitos/Créditos)
CREATE TABLE movimentos_clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente_id INTEGER NOT NULL,
    tipo VARCHAR(20) NOT NULL CHECK(tipo IN ('debito', 'credito')),
    valor DECIMAL(10,2) NOT NULL,
    data DATE NOT NULL,
    descricao TEXT NOT NULL,
    status VARCHAR(20) DEFAULT 'pendente' CHECK(status IN ('pendente', 'pago')),
    data_registro DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (cliente_id) REFERENCES clientes(id) ON DELETE CASCADE
);

-- Tabela de Pagamentos de Clientes
CREATE TABLE pagamentos_clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente_id INTEGER NOT NULL,
    valor DECIMAL(10,2) NOT NULL,
    forma_pagamento VARCHAR(50) NOT NULL,
    data DATE NOT NULL,
    observacoes TEXT,
    data_registro DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (cliente_id) REFERENCES clientes(id) ON DELETE CASCADE
);

-- Tabela de Atendimentos
CREATE TABLE atendimentos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente_id INTEGER NOT NULL,
    cliente_nome VARCHAR(200) NOT NULL,
    cliente_telefone VARCHAR(20) NOT NULL,
    data DATE NOT NULL,
    hora TIME NOT NULL,
    servico VARCHAR(200) NOT NULL,
    status VARCHAR(50) DEFAULT 'agendado' CHECK(status IN ('agendado', 'confirmado', 'em-atendimento', 'concluido', 'cancelado')),
    observacoes TEXT,
    data_criacao DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (cliente_id) REFERENCES clientes(id) ON DELETE CASCADE
);

-- Tabela de Caixa
CREATE TABLE caixa (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tipo VARCHAR(20) NOT NULL CHECK(tipo IN ('entrada', 'saida')),
    valor DECIMAL(10,2) NOT NULL,
    data DATE NOT NULL,
    categoria VARCHAR(100) NOT NULL,
    forma_pagamento VARCHAR(50) NOT NULL,
    descricao TEXT NOT NULL,
    observacoes TEXT,
    data_registro DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Tabela de Despesas
CREATE TABLE despesas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    descricao VARCHAR(200) NOT NULL,
    categoria VARCHAR(100) NOT NULL,
    valor DECIMAL(10,2) NOT NULL,
    data_vencimento DATE NOT NULL,
    status VARCHAR(50) DEFAULT 'pendente' CHECK(status IN ('pendente', 'paga', 'atrasada')),
    forma_pagamento VARCHAR(50),
    fornecedor VARCHAR(200),
    observacoes TEXT,
    data_cadastro DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Tabela de Preferências do Sistema
CREATE TABLE preferencias_sistema (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario_id INTEGER NOT NULL,
    notificacoes BOOLEAN DEFAULT 0,
    modo_escuro BOOLEAN DEFAULT 0,
    backup_automatico BOOLEAN DEFAULT 1,
    sons_sistema BOOLEAN DEFAULT 0,
    data_atualizacao DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE
);

-- Tabela de Log de Atividades
CREATE TABLE log_atividades (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario_id INTEGER NOT NULL,
    acao VARCHAR(200) NOT NULL,
    descricao TEXT,
    ip_address VARCHAR(50),
    data_hora DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE
);

-- ====================================
-- ÍNDICES PARA MELHOR PERFORMANCE
-- ====================================

CREATE INDEX idx_clientes_nome ON clientes(nome);
CREATE INDEX idx_clientes_telefone ON clientes(telefone);
CREATE INDEX idx_clientes_email ON clientes(email);
CREATE INDEX idx_clientes_status ON clientes(status);

CREATE INDEX idx_movimentos_cliente ON movimentos_clientes(cliente_id);
CREATE INDEX idx_movimentos_data ON movimentos_clientes(data);
CREATE INDEX idx_movimentos_status ON movimentos_clientes(status);

CREATE INDEX idx_pagamentos_cliente ON pagamentos_clientes(cliente_id);
CREATE INDEX idx_pagamentos_data ON pagamentos_clientes(data);

CREATE INDEX idx_atendimentos_cliente ON atendimentos(cliente_id);
CREATE INDEX idx_atendimentos_data ON atendimentos(data);
CREATE INDEX idx_atendimentos_status ON atendimentos(status);

CREATE INDEX idx_caixa_tipo ON caixa(tipo);
CREATE INDEX idx_caixa_data ON caixa(data);
CREATE INDEX idx_caixa_categoria ON caixa(categoria);

CREATE INDEX idx_despesas_status ON despesas(status);
CREATE INDEX idx_despesas_vencimento ON despesas(data_vencimento);
CREATE INDEX idx_despesas_categoria ON despesas(categoria);

CREATE INDEX idx_log_usuario ON log_atividades(usuario_id);
CREATE INDEX idx_log_data ON log_atividades(data_hora);

-- ====================================
-- VIEWS ÚTEIS
-- ====================================

-- View de Saldo de Clientes
CREATE VIEW v_saldo_clientes AS
SELECT 
    c.id,
    c.nome,
    c.telefone,
    c.email,
    COALESCE(SUM(CASE WHEN m.tipo = 'debito' THEN m.valor ELSE 0 END), 0) as total_debito,
    COALESCE(SUM(CASE WHEN m.tipo = 'credito' THEN m.valor ELSE 0 END), 0) as total_credito,
    COALESCE(SUM(p.valor), 0) as total_pago,
    (COALESCE(SUM(CASE WHEN m.tipo = 'debito' THEN m.valor ELSE 0 END), 0) - 
     COALESCE(SUM(CASE WHEN m.tipo = 'credito' THEN m.valor ELSE 0 END), 0) - 
     COALESCE(SUM(p.valor), 0)) as saldo_devedor
FROM clientes c
LEFT JOIN movimentos_clientes m ON c.id = m.cliente_id
LEFT JOIN pagamentos_clientes p ON c.id = p.cliente_id
GROUP BY c.id, c.nome, c.telefone, c.email;

-- View de Resumo Financeiro
CREATE VIEW v_resumo_financeiro AS
SELECT 
    (SELECT COALESCE(SUM(valor), 0) FROM caixa WHERE tipo = 'entrada') as total_entradas,
    (SELECT COALESCE(SUM(valor), 0) FROM caixa WHERE tipo = 'saida') as total_saidas,
    (SELECT COALESCE(SUM(valor), 0) FROM despesas WHERE status = 'paga') as despesas_pagas,
    (SELECT COALESCE(SUM(valor), 0) FROM despesas WHERE status = 'pendente') as despesas_pendentes,
    ((SELECT COALESCE(SUM(valor), 0) FROM caixa WHERE tipo = 'entrada') - 
     (SELECT COALESCE(SUM(valor), 0) FROM caixa WHERE tipo = 'saida')) as saldo_caixa;

-- View de Atendimentos do Dia
CREATE VIEW v_atendimentos_hoje AS
SELECT 
    a.id,
    a.cliente_nome,
    a.cliente_telefone,
    a.hora,
    a.servico,
    a.status,
    a.observacoes
FROM atendimentos a
WHERE a.data = DATE('now')
ORDER BY a.hora;

-- ====================================
-- TRIGGERS
-- ====================================

-- Trigger para atualizar data_atualizacao em usuarios
CREATE TRIGGER tr_usuarios_update 
AFTER UPDATE ON usuarios
BEGIN
    UPDATE usuarios SET data_atualizacao = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

-- Trigger para atualizar data_atualizacao em clientes
CREATE TRIGGER tr_clientes_update 
AFTER UPDATE ON clientes
BEGIN
    UPDATE clientes SET data_atualizacao = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

-- Trigger para registrar atividade ao criar cliente
CREATE TRIGGER tr_log_cliente_insert
AFTER INSERT ON clientes
BEGIN
    INSERT INTO log_atividades (usuario_id, acao, descricao)
    VALUES (1, 'Cadastro de Cliente', 'Cliente ' || NEW.nome || ' foi cadastrado');
END;

-- Trigger para registrar atividade ao criar atendimento
CREATE TRIGGER tr_log_atendimento_insert
AFTER INSERT ON atendimentos
BEGIN
    INSERT INTO log_atividades (usuario_id, acao, descricao)
    VALUES (1, 'Agendamento', 'Atendimento agendado para ' || NEW.cliente_nome);
END;

-- ====================================
-- DADOS INICIAIS (EXEMPLO)
-- ====================================

-- Inserir usuário admin padrão (senha: 123456)
INSERT INTO usuarios (nome, email, senha, telefone, tipo_usuario) 
VALUES ('Administrador', 'admin@sistema.com', '123456', '11987654321', 'admin');

-- Inserir dados da empresa exemplo
INSERT INTO empresa (nome, cnpj, responsavel, email, telefone, endereco) 
VALUES ('Minha Empresa Ltda', '00.000.000/0000-00', 'Administrador', 'contato@minhaempresa.com', '11987654321', 'Rua Exemplo, 123 - São Paulo/SP');

-- Inserir preferências padrão
INSERT INTO preferencias_sistema (usuario_id, backup_automatico) 
VALUES (1, 1);

-- ====================================
-- CONSULTAS ÚTEIS
-- ====================================

-- Total de clientes ativos
-- SELECT COUNT(*) as total_clientes FROM clientes WHERE status = 'ativo';

-- Clientes com saldo devedor
-- SELECT * FROM v_saldo_clientes WHERE saldo_devedor > 0 ORDER BY saldo_devedor DESC;

-- Resumo financeiro
-- SELECT * FROM v_resumo_financeiro;

-- Atendimentos de hoje
-- SELECT * FROM v_atendimentos_hoje;

-- Despesas vencendo em 7 dias
-- SELECT * FROM despesas WHERE status = 'pendente' AND data_vencimento BETWEEN DATE('now') AND DATE('now', '+7 days') ORDER BY data_vencimento;

-- Top 10 categorias de despesas
-- SELECT categoria, COUNT(*) as quantidade, SUM(valor) as total FROM despesas GROUP BY categoria ORDER BY total DESC LIMIT 10;

-- Movimentação de caixa por período
-- SELECT DATE(data) as dia, SUM(CASE WHEN tipo = 'entrada' THEN valor ELSE 0 END) as entradas, SUM(CASE WHEN tipo = 'saida' THEN valor ELSE 0 END) as saidas FROM caixa WHERE data BETWEEN '2026-01-01' AND '2026-12-31' GROUP BY DATE(data) ORDER BY dia;
