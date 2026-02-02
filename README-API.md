# API REST - Sistema Empresarial

## 🚀 Instalação e Configuração

### 1. Instalar Dependências Python

```bash
# Navegue até a pasta do projeto
cd "d:\2026\full stack\Sistema Web"

# Instale as dependências
pip install -r requirements.txt
```

**Dependências:**
- Flask 3.0.0 - Framework web
- Flask-CORS 4.0.0 - CORS para permitir requisições do frontend
- PyJWT 2.8.0 - Autenticação com JWT tokens

### 2. Inicializar Banco de Dados

```bash
# Execute o script de inicialização
python init_database.py
```

### 3. Iniciar API

```bash
# Inicie o servidor
python api.py
```

A API estará rodando em: **http://localhost:5000**

---

## 📡 Endpoints da API

### Autenticação

#### POST `/api/auth/register`
Registrar novo usuário

**Body:**
```json
{
  "nome": "João Silva",
  "email": "joao@email.com",
  "senha": "123456",
  "telefone": "11987654321"
}
```

**Response:**
```json
{
  "success": true,
  "token": "eyJ0eXAiOiJKV1QiLCJ...",
  "user": {
    "id": 1,
    "nome": "João Silva",
    "email": "joao@email.com"
  }
}
```

#### POST `/api/auth/login`
Login de usuário

**Body:**
```json
{
  "email": "joao@email.com",
  "senha": "123456"
}
```

**Response:**
```json
{
  "success": true,
  "token": "eyJ0eXAiOiJKV1QiLCJ...",
  "user": {
    "id": 1,
    "nome": "João Silva",
    "email": "joao@email.com"
  }
}
```

---

### Clientes

#### GET `/api/clientes`
Listar todos os clientes

**Headers:**
```
Authorization: Bearer {token}
```

**Response:**
```json
[
  {
    "id": 1,
    "nome": "João Pedro Santos",
    "telefone": "11987654321",
    "email": "joao@email.com",
    ...
  }
]
```

#### GET `/api/clientes/{id}`
Buscar cliente por ID

#### POST `/api/clientes`
Criar novo cliente

**Body:**
```json
{
  "nome": "Maria Silva",
  "telefone": "11987654321",
  "email": "maria@email.com",
  "cpf": "123.456.789-00",
  "cidade": "São Paulo",
  "estado": "SP",
  ...
}
```

#### PUT `/api/clientes/{id}`
Atualizar cliente

#### DELETE `/api/clientes/{id}`
Deletar cliente

---

### Atendimentos

#### GET `/api/atendimentos`
Listar todos os atendimentos

#### POST `/api/atendimentos`
Criar novo atendimento

**Body:**
```json
{
  "cliente_id": 1,
  "cliente_nome": "João Pedro",
  "cliente_telefone": "11987654321",
  "data": "2026-02-10",
  "hora": "14:00",
  "servico": "Consulta",
  "status": "agendado",
  "observacoes": "Primeira consulta"
}
```

---

### Caixa

#### GET `/api/caixa`
Listar movimentos de caixa

#### POST `/api/caixa`
Criar movimento de caixa

**Body:**
```json
{
  "tipo": "entrada",
  "valor": 250.00,
  "data": "2026-02-02",
  "categoria": "Venda",
  "forma_pagamento": "PIX",
  "descricao": "Venda de produto X",
  "observacoes": ""
}
```

---

### Despesas

#### GET `/api/despesas`
Listar despesas

#### POST `/api/despesas`
Criar despesa

**Body:**
```json
{
  "descricao": "Conta de luz",
  "categoria": "Luz",
  "valor": 350.00,
  "data_vencimento": "2026-02-15",
  "status": "pendente",
  "forma_pagamento": null,
  "fornecedor": "Companhia de Energia",
  "observacoes": ""
}
```

---

### Relatórios

#### GET `/api/relatorios/financeiro`
Resumo financeiro

**Response:**
```json
{
  "total_entradas": 5000.00,
  "total_saidas": 2000.00,
  "despesas_pagas": 1500.00,
  "despesas_pendentes": 800.00,
  "saldo_caixa": 3000.00
}
```

#### GET `/api/relatorios/saldo-clientes`
Saldo devedor dos clientes

---

### Estatísticas

#### GET `/api/estatisticas`
Estatísticas gerais do sistema

**Response:**
```json
{
  "total_clientes": 15,
  "total_atendimentos": 45,
  "total_despesas": 12,
  "atendimentos_hoje": 3,
  "total_entradas": 5000.00,
  "total_saidas": 2000.00,
  "saldo_caixa": 3000.00
}
```

---

### Health Check

#### GET `/api/health`
Verificar se API está funcionando (não requer autenticação)

**Response:**
```json
{
  "status": "ok",
  "timestamp": "2026-02-02T10:30:00",
  "version": "1.0.0"
}
```

---

## 🔐 Autenticação

A API usa **JWT (JSON Web Tokens)** para autenticação.

### Fluxo de Autenticação

1. **Registrar** ou **Login**: Obtenha um token
2. **Incluir token** em todas as requisições protegidas:
   ```
   Authorization: Bearer {seu-token-aqui}
   ```
3. Token válido por **24 horas**

### Exemplo com JavaScript

```javascript
// Login
const response = await fetch('http://localhost:5000/api/auth/login', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    email: 'usuario@email.com',
    senha: '123456'
  })
});

const data = await response.json();
const token = data.token;

// Usar token em requisições
const clientesResponse = await fetch('http://localhost:5000/api/clientes', {
  headers: {
    'Authorization': `Bearer ${token}`
  }
});

const clientes = await clientesResponse.json();
```

---

## 💻 Integração com Frontend

### 1. Incluir Scripts no HTML

```html
<!-- Incluir antes do fechamento </body> -->
<script src="loading-system.js"></script>
<script src="api-client.js"></script>
<script src="sistema.js"></script>
```

### 2. Usar API Client

```javascript
// Login com loading
document.getElementById('btnLogin').addEventListener('click', async function() {
    const email = document.getElementById('email').value;
    const senha = document.getElementById('senha').value;
    
    await apiCallWithLoading(
        this,
        () => apiClient.login(email, senha),
        'Login realizado com sucesso!'
    );
    
    window.location.href = 'sistema-principal.html';
});

// Cadastrar cliente
document.getElementById('btnSalvar').addEventListener('click', async function() {
    const cliente = {
        nome: document.getElementById('nome').value,
        telefone: document.getElementById('telefone').value,
        email: document.getElementById('email').value,
        // ... outros campos
    };
    
    await apiCallWithLoading(
        this,
        () => apiClient.createCliente(cliente),
        'Cliente cadastrado!'
    );
});

// Carregar dados com loading fullscreen
async function carregarDados() {
    const loadingId = loadingSystem.showFullscreenLoading('Carregando...');
    
    try {
        const clientes = await apiClient.getClientes();
        // Processar dados...
        loadingSystem.hideFullscreenLoading(loadingId);
    } catch (error) {
        loadingSystem.hideFullscreenLoading(loadingId);
        alert('Erro: ' + error.message);
    }
}
```

---

## 🎨 Sistema de Loading

### Loading em Botões

```javascript
// Iniciar loading
const loaderId = await loadingSystem.startButtonLoading(
    button,           // Elemento do botão
    'Salvando',       // Texto durante loading
    2000              // Duração estimada (ms)
);

// Parar loading (sucesso)
loadingSystem.stopButtonLoading(loaderId, true);

// Parar loading (erro)
loadingSystem.stopButtonLoading(loaderId, false);
```

### Loading Fullscreen

```javascript
// Mostrar loading fullscreen
const intervalId = loadingSystem.showFullscreenLoading('Processando dados...');

// Esconder loading
loadingSystem.hideFullscreenLoading(intervalId);
```

---

## 🛠️ Comandos Úteis

### Desenvolvimento

```bash
# Iniciar API em modo debug
python api.py

# Testar API
curl http://localhost:5000/api/health

# Ver logs em tempo real
python api.py 2>&1 | tee api.log
```

### Produção

```bash
# Instalar servidor WSGI (recomendado)
pip install gunicorn

# Rodar com gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 api:app

# Com logs
gunicorn -w 4 -b 0.0.0.0:5000 api:app --access-logfile - --error-logfile -
```

---

## 🔒 Segurança

### Em Produção, SEMPRE:

1. **Mude o SECRET_KEY** em `api.py`:
   ```python
   app.config['SECRET_KEY'] = 'chave-super-secreta-gerada-aleatoriamente'
   ```

2. **Use HTTPS** (não HTTP):
   - Configure SSL/TLS
   - Use certificado válido

3. **Proteja o banco de dados**:
   - Permissões adequadas
   - Backups regulares

4. **Configure CORS** adequadamente:
   ```python
   CORS(app, origins=['https://seudominio.com'])
   ```

5. **Use variáveis de ambiente**:
   ```python
   import os
   app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')
   ```

---

## 📊 Testes da API

### Teste Manual com cURL

```bash
# Health check
curl http://localhost:5000/api/health

# Login
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@sistema.com","senha":"123456"}'

# Listar clientes (com token)
curl http://localhost:5000/api/clientes \
  -H "Authorization: Bearer SEU_TOKEN_AQUI"
```

### Teste com Postman/Insomnia

1. Importe a collection
2. Configure variável `{{baseURL}}`: `http://localhost:5000/api`
3. Faça login para obter token
4. Configure token nas requisições

---

## 🐛 Troubleshooting

### Erro: "Token inválido"
- Verifique se o token está sendo enviado no header
- Token expira em 24h, faça login novamente

### Erro: "CORS policy"
- Verifique se Flask-CORS está instalado
- API deve estar rodando

### Erro: "Database locked"
- Feche outras conexões ao banco
- Use transações curtas

### API não inicia
- Verifique se a porta 5000 está livre
- Instale todas as dependências: `pip install -r requirements.txt`

---

## 📞 Suporte

Para problemas ou dúvidas:
- Email: suporte@sistema.com
- GitHub Issues: [Link]

---

**Sistema Empresarial API v1.0** © 2026
