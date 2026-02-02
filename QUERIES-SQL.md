# QUERIES SQL ÚTEIS - SISTEMA EMPRESARIAL

## 📊 CONSULTAS DE RELATÓRIOS

### 1. Clientes com Maior Saldo Devedor
```sql
SELECT 
    nome,
    telefone,
    email,
    saldo_devedor
FROM v_saldo_clientes
WHERE saldo_devedor > 0
ORDER BY saldo_devedor DESC
LIMIT 10;
```

### 2. Faturamento Mensal (Últimos 12 Meses)
```sql
SELECT 
    strftime('%Y-%m', data) as mes,
    SUM(valor) as faturamento
FROM caixa
WHERE tipo = 'entrada'
  AND data >= date('now', '-12 months')
GROUP BY strftime('%Y-%m', data)
ORDER BY mes DESC;
```

### 3. Despesas por Categoria
```sql
SELECT 
    categoria,
    COUNT(*) as quantidade,
    SUM(valor) as total,
    ROUND(AVG(valor), 2) as media
FROM despesas
GROUP BY categoria
ORDER BY total DESC;
```

### 4. Atendimentos por Status
```sql
SELECT 
    status,
    COUNT(*) as quantidade,
    ROUND((COUNT(*) * 100.0) / (SELECT COUNT(*) FROM atendimentos), 2) as percentual
FROM atendimentos
GROUP BY status
ORDER BY quantidade DESC;
```

### 5. Top 10 Clientes por Valor Total
```sql
SELECT 
    c.nome,
    c.telefone,
    COUNT(DISTINCT a.id) as total_atendimentos,
    COALESCE(SUM(m.valor), 0) as valor_total
FROM clientes c
LEFT JOIN atendimentos a ON c.id = a.cliente_id
LEFT JOIN movimentos_clientes m ON c.id = m.cliente_id AND m.tipo = 'debito'
GROUP BY c.id, c.nome, c.telefone
ORDER BY valor_total DESC
LIMIT 10;
```

## 💰 CONSULTAS FINANCEIRAS

### 6. Fluxo de Caixa Diário (Últimos 30 Dias)
```sql
SELECT 
    data,
    SUM(CASE WHEN tipo = 'entrada' THEN valor ELSE 0 END) as entradas,
    SUM(CASE WHEN tipo = 'saida' THEN valor ELSE 0 END) as saidas,
    SUM(CASE WHEN tipo = 'entrada' THEN valor ELSE -valor END) as saldo_dia
FROM caixa
WHERE data >= date('now', '-30 days')
GROUP BY data
ORDER BY data DESC;
```

### 7. Despesas Vencidas ou Vencendo em 7 Dias
```sql
SELECT 
    descricao,
    categoria,
    valor,
    data_vencimento,
    CASE 
        WHEN data_vencimento < date('now') THEN 'Vencida'
        ELSE 'Vence em ' || (julianday(data_vencimento) - julianday('now')) || ' dias'
    END as situacao
FROM despesas
WHERE status = 'pendente'
  AND data_vencimento <= date('now', '+7 days')
ORDER BY data_vencimento;
```

### 8. Receita x Despesa (Comparativo Mensal)
```sql
SELECT 
    strftime('%Y-%m', data) as mes,
    SUM(CASE WHEN tipo = 'entrada' THEN valor ELSE 0 END) as receita,
    SUM(CASE WHEN tipo = 'saida' THEN valor ELSE 0 END) as despesa,
    SUM(CASE WHEN tipo = 'entrada' THEN valor ELSE -valor END) as resultado
FROM caixa
WHERE data >= date('now', '-6 months')
GROUP BY strftime('%Y-%m', data)
ORDER BY mes DESC;
```

### 9. Análise de Formas de Pagamento
```sql
SELECT 
    forma_pagamento,
    COUNT(*) as quantidade,
    SUM(valor) as total,
    ROUND((SUM(valor) * 100.0) / (SELECT SUM(valor) FROM caixa WHERE tipo = 'entrada'), 2) as percentual
FROM caixa
WHERE tipo = 'entrada'
GROUP BY forma_pagamento
ORDER BY total DESC;
```

### 10. Lucratividade por Categoria de Entrada
```sql
SELECT 
    categoria,
    SUM(valor) as receita,
    COUNT(*) as transacoes,
    ROUND(AVG(valor), 2) as ticket_medio
FROM caixa
WHERE tipo = 'entrada'
GROUP BY categoria
ORDER BY receita DESC;
```

## 📅 CONSULTAS DE ATENDIMENTOS

### 11. Agenda da Semana
```sql
SELECT 
    data,
    hora,
    cliente_nome,
    cliente_telefone,
    servico,
    status
FROM atendimentos
WHERE data BETWEEN date('now', 'weekday 0', '-7 days') 
  AND date('now', 'weekday 0')
ORDER BY data, hora;
```

### 12. Taxa de Comparecimento
```sql
SELECT 
    COUNT(CASE WHEN status = 'concluido' THEN 1 END) as compareceram,
    COUNT(CASE WHEN status = 'cancelado' THEN 1 END) as cancelaram,
    COUNT(*) as total,
    ROUND((COUNT(CASE WHEN status = 'concluido' THEN 1 END) * 100.0) / COUNT(*), 2) as taxa_comparecimento
FROM atendimentos
WHERE data >= date('now', '-30 days');
```

### 13. Horários Mais Agendados
```sql
SELECT 
    hora,
    COUNT(*) as quantidade
FROM atendimentos
WHERE status IN ('confirmado', 'concluido')
GROUP BY hora
ORDER BY quantidade DESC
LIMIT 5;
```

### 14. Clientes com Mais Atendimentos
```sql
SELECT 
    c.nome,
    c.telefone,
    COUNT(a.id) as total_atendimentos,
    MAX(a.data) as ultimo_atendimento
FROM clientes c
INNER JOIN atendimentos a ON c.id = a.cliente_id
GROUP BY c.id, c.nome, c.telefone
ORDER BY total_atendimentos DESC
LIMIT 10;
```

## 👥 CONSULTAS DE CLIENTES

### 15. Clientes Novos (Últimos 30 Dias)
```sql
SELECT 
    nome,
    telefone,
    email,
    data_cadastro
FROM clientes
WHERE data_cadastro >= datetime('now', '-30 days')
ORDER BY data_cadastro DESC;
```

### 16. Clientes Inativos (Sem Atendimento há 90 Dias)
```sql
SELECT 
    c.nome,
    c.telefone,
    MAX(a.data) as ultimo_atendimento,
    julianday('now') - julianday(MAX(a.data)) as dias_inativo
FROM clientes c
LEFT JOIN atendimentos a ON c.id = a.cliente_id
GROUP BY c.id, c.nome, c.telefone
HAVING dias_inativo > 90 OR dias_inativo IS NULL
ORDER BY dias_inativo DESC;
```

### 17. Distribuição de Clientes por Cidade
```sql
SELECT 
    cidade,
    COUNT(*) as quantidade,
    ROUND((COUNT(*) * 100.0) / (SELECT COUNT(*) FROM clientes), 2) as percentual
FROM clientes
WHERE cidade IS NOT NULL
GROUP BY cidade
ORDER BY quantidade DESC
LIMIT 10;
```

### 18. Clientes por Origem
```sql
SELECT 
    origem,
    COUNT(*) as quantidade
FROM clientes
WHERE origem IS NOT NULL
GROUP BY origem
ORDER BY quantidade DESC;
```

### 19. Aniversariantes do Mês
```sql
SELECT 
    nome,
    telefone,
    email,
    data_nascimento,
    strftime('%d/%m', data_nascimento) as dia_mes
FROM clientes
WHERE strftime('%m', data_nascimento) = strftime('%m', 'now')
ORDER BY strftime('%d', data_nascimento);
```

## 📈 CONSULTAS DE ANÁLISE

### 20. Evolução de Cadastros (Por Mês)
```sql
SELECT 
    strftime('%Y-%m', data_cadastro) as mes,
    COUNT(*) as novos_clientes
FROM clientes
WHERE data_cadastro >= date('now', '-12 months')
GROUP BY strftime('%Y-%m', data_cadastro)
ORDER BY mes;
```

### 21. Ticket Médio por Categoria de Cliente
```sql
SELECT 
    c.categoria,
    COUNT(DISTINCT c.id) as qtd_clientes,
    COUNT(m.id) as qtd_movimentos,
    COALESCE(SUM(m.valor), 0) as valor_total,
    ROUND(COALESCE(SUM(m.valor), 0) / COUNT(DISTINCT c.id), 2) as ticket_medio
FROM clientes c
LEFT JOIN movimentos_clientes m ON c.id = m.cliente_id AND m.tipo = 'debito'
GROUP BY c.categoria
ORDER BY ticket_medio DESC;
```

### 22. Previsão de Recebimentos (Próximos 30 Dias)
```sql
SELECT 
    c.nome,
    m.valor,
    m.data,
    m.descricao
FROM movimentos_clientes m
INNER JOIN clientes c ON m.cliente_id = c.id
WHERE m.status = 'pendente'
  AND m.tipo = 'debito'
  AND m.data BETWEEN date('now') AND date('now', '+30 days')
ORDER BY m.data;
```

### 23. Taxa de Conversão (Atendimento → Pagamento)
```sql
SELECT 
    COUNT(DISTINCT a.cliente_id) as clientes_atendidos,
    COUNT(DISTINCT p.cliente_id) as clientes_pagantes,
    ROUND((COUNT(DISTINCT p.cliente_id) * 100.0) / COUNT(DISTINCT a.cliente_id), 2) as taxa_conversao
FROM atendimentos a
LEFT JOIN pagamentos_clientes p ON a.cliente_id = p.cliente_id
WHERE a.data >= date('now', '-30 days');
```

### 24. Inadimplência
```sql
SELECT 
    COUNT(DISTINCT cliente_id) as clientes_inadimplentes,
    SUM(valor) as valor_total_inadimplente,
    ROUND(AVG(valor), 2) as ticket_medio
FROM movimentos_clientes
WHERE tipo = 'debito'
  AND status = 'pendente'
  AND data < date('now', '-30 days');
```

### 25. Resumo Executivo Completo
```sql
SELECT 
    (SELECT COUNT(*) FROM clientes WHERE status = 'ativo') as clientes_ativos,
    (SELECT COUNT(*) FROM atendimentos WHERE data = date('now')) as atendimentos_hoje,
    (SELECT COALESCE(SUM(valor), 0) FROM caixa WHERE tipo = 'entrada' AND strftime('%Y-%m', data) = strftime('%Y-%m', 'now')) as receita_mes,
    (SELECT COALESCE(SUM(valor), 0) FROM despesas WHERE status = 'pendente') as despesas_pendentes,
    (SELECT * FROM v_resumo_financeiro) as resumo_financeiro;
```

## 🔄 MANUTENÇÃO E LIMPEZA

### 26. Remover Atendimentos Antigos Cancelados
```sql
DELETE FROM atendimentos
WHERE status = 'cancelado'
  AND data < date('now', '-90 days');
```

### 27. Atualizar Status de Despesas Atrasadas
```sql
UPDATE despesas
SET status = 'atrasada'
WHERE status = 'pendente'
  AND data_vencimento < date('now');
```

### 28. Marcar Clientes Inativos
```sql
UPDATE clientes
SET status = 'inativo'
WHERE id NOT IN (
    SELECT DISTINCT cliente_id 
    FROM atendimentos 
    WHERE data >= date('now', '-180 days')
)
AND status = 'ativo';
```

## 📦 BACKUP E EXPORTAÇÃO

### 29. Exportar Clientes para CSV
```sql
.mode csv
.output clientes_export.csv
SELECT 
    nome, telefone, email, cidade, estado, 
    categoria, status, data_cadastro
FROM clientes
ORDER BY nome;
.output stdout
```

### 30. Exportar Relatório Financeiro
```sql
.mode csv
.output relatorio_financeiro.csv
SELECT 
    data,
    tipo,
    categoria,
    descricao,
    forma_pagamento,
    valor
FROM caixa
WHERE data >= date('now', 'start of month')
ORDER BY data DESC;
.output stdout
```

---

## 💡 DICAS DE OTIMIZAÇÃO

1. **Use ÍNDICES** para consultas frequentes
2. **ANALYZE** periodicamente para atualizar estatísticas
3. **VACUUM** para compactar o banco
4. **EXPLAIN QUERY PLAN** para verificar performance

```sql
-- Analisar banco
ANALYZE;

-- Compactar banco
VACUUM;

-- Ver plano de execução
EXPLAIN QUERY PLAN
SELECT * FROM clientes WHERE telefone = '11987654321';
```

---

**Data de Criação:** 2026-02-02
**Sistema:** Empresarial v1.0
**Banco de Dados:** SQLite3
