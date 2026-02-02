# Sistema Empresarial - Documentação Completa

## 📋 Índice
1. [Visão Geral](#visão-geral)
2. [Estrutura do Projeto](#estrutura-do-projeto)
3. [Banco de Dados](#banco-de-dados)
4. [Instalação e Configuração](#instalação-e-configuração)
5. [Módulos do Sistema](#módulos-do-sistema)
6. [Uso do Sistema](#uso-do-sistema)
7. [Backup e Recuperação](#backup-e-recuperação)

---

## 📌 Visão Geral

Sistema Empresarial completo desenvolvido para gestão de empresas de pequeno e médio porte. Inclui controle de clientes, atendimentos, caixa, despesas, relatórios e muito mais.

**Tecnologias Utilizadas:**
- Frontend: HTML5, CSS3, JavaScript (Vanilla)
- Backend/Dados: LocalStorage (navegador) + SQLite3 (opcional)
- Banco de Dados: SQLite3
- Gráficos: Chart.js 4.4.0
- Ícones: Font Awesome 6.5.1

---

## 📁 Estrutura do Projeto

```
Sistema Web/
├── index-empresa.html          # Tela de login
├── criar-conta.html            # Cadastro de nova conta
├── sistema-principal.html      # Dashboard principal
├── sistema.js                  # API JavaScript
│
├── Módulos/
│   ├── clientes-sistema.html      # Cadastro de clientes
│   ├── conta_clientes.html        # Conta e movimentações
│   ├── atendimento.html           # Marcar atendimentos
│   ├── agenda.html                # Visualizar agenda
│   ├── caixa.html                 # Controle de caixa
│   ├── dispesas.html              # Controle de despesas
│   ├── relatorios.html            # Relatórios gerenciais
│   ├── conta-sistema.html         # Configurações
│   └── perfil-sistema.html        # Perfil do usuário
│
├── Banco de Dados/
│   ├── database.sql               # Script de criação do BD
│   ├── init_database.py           # Inicializador Python
│   └── sistema_empresarial.db     # Banco SQLite3 (gerado)
│
└── Documentação/
    ├── README.md                  # Este arquivo
    ├── DOCUMENTACAO-FINAL.txt     # Documentação detalhada
    └── GUIA-RAPIDO-USO.txt        # Guia rápido
```

---

## 🗄️ Banco de Dados

### Tabelas Principais

#### 1. **usuarios**
Armazena dados dos usuários do sistema.
```sql
- id (PK)
- nome
- email (UNIQUE)
- senha
- telefone
- tipo_usuario
- status
- data_criacao
- data_atualizacao
```

#### 2. **clientes**
Cadastro completo de clientes.
```sql
- id (PK)
- nome, cpf, rg, cnpj
- telefone, email, whatsapp
- endereco completo (cep, rua, numero, bairro, cidade, estado)
- data_nascimento, profissao, estado_civil
- categoria, status, observacoes
```

#### 3. **movimentos_clientes**
Débitos e créditos dos clientes.
```sql
- id (PK)
- cliente_id (FK)
- tipo (debito/credito)
- valor, data, descricao
- status (pendente/pago)
```

#### 4. **pagamentos_clientes**
Pagamentos recebidos dos clientes.
```sql
- id (PK)
- cliente_id (FK)
- valor, forma_pagamento
- data, observacoes
```

#### 5. **atendimentos**
Agendamentos de atendimentos.
```sql
- id (PK)
- cliente_id (FK)
- data, hora, servico
- status (agendado/confirmado/concluido/cancelado)
```

#### 6. **caixa**
Movimentações de entrada e saída.
```sql
- id (PK)
- tipo (entrada/saida)
- valor, data, categoria
- forma_pagamento, descricao
```

#### 7. **despesas**
Controle de despesas da empresa.
```sql
- id (PK)
- descricao, categoria, valor
- data_vencimento, status
- fornecedor, observacoes
```

### Views Úteis

- **v_saldo_clientes**: Saldo devedor de cada cliente
- **v_resumo_financeiro**: Resumo financeiro geral
- **v_atendimentos_hoje**: Atendimentos do dia atual

---

## 🚀 Instalação e Configuração

### Método 1: Uso com LocalStorage (Mais Simples)

1. **Abra o arquivo no navegador:**
   ```
   Abra: index-empresa.html
   ```

2. **Crie uma conta:**
   - Clique em "Criar Conta Grátis"
   - Preencha os dados
   - Faça login

3. **Pronto!** O sistema usa o LocalStorage do navegador.

### Método 2: Uso com SQLite3 (Recomendado para Produção)

1. **Instale Python 3:**
   - Download: https://www.python.org/downloads/
   - Versão mínima: Python 3.7+

2. **Inicialize o banco de dados:**
   ```bash
   # No terminal/cmd, navegue até a pasta do projeto
   cd "d:\2026\full stack\Sistema Web"
   
   # Execute o inicializador
   python init_database.py
   ```

3. **Verifique o banco criado:**
   ```bash
   sqlite3 sistema_empresarial.db
   
   # Dentro do SQLite:
   .tables                    # Ver tabelas
   SELECT * FROM clientes;    # Ver clientes
   .quit                      # Sair
   ```

4. **Conecte ao backend:**
   - Configure um servidor backend (Node.js, Python Flask, PHP)
   - Conecte ao banco SQLite3
   - Substitua as chamadas localStorage por API REST

---

## 🎯 Módulos do Sistema

### 1. **Clientes** (`clientes-sistema.html`)
- Cadastro completo com 30+ campos
- Busca por nome, telefone, email
- Edição e exclusão de clientes
- Exportação para CSV

**Campos principais:**
- Dados Pessoais (nome, nascimento, sexo, estado civil)
- Documentos (CPF, RG, CNPJ, profissão)
- Contato (telefones, email, WhatsApp)
- Endereço completo
- Categorização e observações

### 2. **Conta de Clientes** (`conta_clientes.html`)
- Movimentações financeiras (débitos/créditos)
- Registro de pagamentos
- Status: Pago/Pendente
- Histórico completo
- Estatísticas: Total Débito, Total Pago, Saldo Devedor

### 3. **Atendimentos** (`atendimento.html`)
- Agendamento de atendimentos
- Seleção de cliente da base
- Data, horário, tipo de serviço
- Status: Agendado, Confirmado, Em Atendimento, Concluído, Cancelado
- Filtros por status e período

### 4. **Agenda** (`agenda.html`)
- Calendário mensal interativo
- Visualização de eventos por dia
- Informações da empresa editáveis
- Estatísticas de atendimentos
- Navegação entre meses

### 5. **Caixa** (`caixa.html`)
- Registro de entradas e saídas
- Categorização automática
- Formas de pagamento
- Filtros por tipo, período e datas
- Estatísticas: Total Entradas, Saídas, Saldo

### 6. **Despesas** (`dispesas.html`)
- Cadastro de despesas
- 16 categorias predefinidas
- Status: Pendente, Paga, Atrasada
- Data de vencimento
- Filtros avançados
- Alerta de despesas vencendo

### 7. **Relatórios** (`relatorios.html`)
- 6 tipos de relatórios:
  - Financeiro (entradas, saídas, saldo)
  - Clientes (lista completa)
  - Despesas (análise detalhada)
  - Atendimentos (histórico)
  - Caixa (movimentação)
  - Geral (visão completa)
- Filtros por período
- Exportação e impressão

### 8. **Configurações** (`conta-sistema.html`)
- Dados da empresa
- Preferências do sistema
- Backup e restauração
- Gerenciamento de dados
- Alteração de senha

### 9. **Meu Perfil** (`perfil-sistema.html`)
- Dados pessoais do usuário
- Estatísticas de uso
- Histórico de atividades
- Segurança da conta

---

## 💡 Uso do Sistema

### Primeiro Acesso

1. **Criar Conta:**
   - Abra `criar-conta.html` ou clique em "Criar Conta Grátis" no login
   - Preencha: Nome empresa, Responsável, Email, Telefone, Senha
   - Clique em "Criar Conta"

2. **Fazer Login:**
   - Email: seu email cadastrado
   - Senha: sua senha
   - Clique em "Entrar"

3. **Configurar Empresa:**
   - Vá em "Configurações"
   - Preencha os dados da empresa
   - Salve as informações

### Fluxo de Trabalho Recomendado

1. **Cadastrar Clientes:**
   - Menu → Clientes
   - Botão "Novo Cliente"
   - Preencha os dados
   - Salvar

2. **Agendar Atendimentos:**
   - Menu → Marcar Atendimento
   - Selecione o cliente
   - Escolha data, hora e serviço
   - Confirme o agendamento

3. **Registrar Pagamentos:**
   - Menu → Conta de Clientes
   - Busque o cliente
   - Aba "Pagamentos"
   - Registre o pagamento recebido

4. **Controlar Caixa:**
   - Menu → Caixa
   - Aba "Nova Entrada" ou "Nova Saída"
   - Preencha os dados
   - Salvar

5. **Lançar Despesas:**
   - Menu → Despesas
   - Preencha descrição, valor, vencimento
   - Defina status (Pendente/Paga)
   - Cadastrar

6. **Gerar Relatórios:**
   - Menu → Relatórios
   - Escolha o tipo de relatório
   - Defina o período (opcional)
   - Clique no card do relatório
   - Exportar ou Imprimir

---

## 💾 Backup e Recuperação

### Backup Manual (LocalStorage)

1. **Exportar Dados:**
   - Menu → Configurações
   - Seção "Gerenciamento de Dados"
   - Botão "Exportar Dados"
   - Arquivo JSON será baixado

2. **Importar Dados:**
   - Menu → Configurações
   - Botão "Importar Dados"
   - Selecione o arquivo JSON
   - Confirme a importação

### Backup do Banco SQLite3

```bash
# Backup completo
sqlite3 sistema_empresarial.db .dump > backup.sql

# Restaurar backup
sqlite3 novo_banco.db < backup.sql

# Copiar banco
cp sistema_empresarial.db backup_sistema.db
```

### Backup Automático

Configure nas Preferências do Sistema:
- Menu → Configurações
- Seção "Preferências"
- Ative "Backup Automático"

---

## 🔐 Segurança

### Boas Práticas

1. **Senhas Fortes:**
   - Mínimo 6 caracteres
   - Misture letras, números e símbolos
   - Troque regularmente (Menu → Meu Perfil)

2. **Backup Regular:**
   - Faça backup semanal dos dados
   - Armazene em local seguro
   - Teste a restauração periodicamente

3. **Controle de Acesso:**
   - Não compartilhe suas credenciais
   - Deslogue ao sair (Menu → Meu Perfil → Sair)

4. **Dados Sensíveis:**
   - O sistema armazena localmente (LocalStorage)
   - Use HTTPS em produção
   - Criptografe backups importantes

---

## 📊 Estrutura de Dados (LocalStorage)

```javascript
// Chaves do LocalStorage
sistema_usuarios         // Array de usuários
sistema_user            // Usuário logado
sistema_clientes        // Array de clientes
sistema_atendimentos    // Array de atendimentos
sistema_caixa           // Array de movimentos de caixa
sistema_despesas        // Array de despesas
sistema_empresa         // Dados da empresa
sistema_info_empresa    // Informações adicionais
sistema_preferencias    // Preferências do sistema
sistema_perfil_[email]  // Perfil de cada usuário
sistema_mov_[id]        // Movimentos por cliente
sistema_pag_[id]        // Pagamentos por cliente
```

---

## 🛠️ Comandos Úteis SQLite3

```sql
-- Conectar ao banco
sqlite3 sistema_empresarial.db

-- Listar tabelas
.tables

-- Ver estrutura de uma tabela
.schema clientes

-- Modo coluna para melhor visualização
.mode column
.headers on

-- Consultas úteis
SELECT COUNT(*) FROM clientes WHERE status='ativo';
SELECT * FROM v_resumo_financeiro;
SELECT * FROM v_saldo_clientes WHERE saldo_devedor > 0;

-- Exportar para CSV
.mode csv
.output clientes.csv
SELECT * FROM clientes;
.output stdout

-- Sair
.quit
```

---

## 📞 Suporte

Para dúvidas, sugestões ou reportar problemas:
- Email: suporte@sistema.com
- GitHub: [Criar Issue]

---

## 📄 Licença

Sistema Empresarial © 2026
Todos os direitos reservados.

---

## 🎉 Pronto para Usar!

O sistema está 100% funcional e pronto para uso imediato. Basta abrir `index-empresa.html` no navegador e começar a usar!

**Boa sorte com seu negócio! 🚀**
