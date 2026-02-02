/**
 * API CLIENT - Cliente JavaScript para API REST
 * Conecta frontend ao backend Python/Flask
 */

class APIClient {
    constructor() {
        this.baseURL = 'http://localhost:5000/api';
        this.token = localStorage.getItem('api_token');
    }

    // ==================== UTILIDADES ====================

    getHeaders() {
        const headers = {
            'Content-Type': 'application/json'
        };
        
        if (this.token) {
            headers['Authorization'] = `Bearer ${this.token}`;
        }
        
        return headers;
    }

    async request(endpoint, options = {}) {
        const url = `${this.baseURL}${endpoint}`;
        
        const config = {
            ...options,
            headers: this.getHeaders()
        };

        try {
            const response = await fetch(url, config);
            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.error || 'Erro na requisição');
            }

            return data;
        } catch (error) {
            console.error('Erro na API:', error);
            throw error;
        }
    }

    setToken(token) {
        this.token = token;
        localStorage.setItem('api_token', token);
    }

    clearToken() {
        this.token = null;
        localStorage.removeItem('api_token');
    }

    // ==================== AUTENTICAÇÃO ====================

    async register(nome, email, senha, telefone) {
        const data = await this.request('/auth/register', {
            method: 'POST',
            body: JSON.stringify({ nome, email, senha, telefone })
        });

        if (data.token) {
            this.setToken(data.token);
        }

        return data;
    }

    async login(email, senha) {
        const data = await this.request('/auth/login', {
            method: 'POST',
            body: JSON.stringify({ email, senha })
        });

        if (data.token) {
            this.setToken(data.token);
        }

        return data;
    }

    logout() {
        this.clearToken();
    }

    // ==================== CLIENTES ====================

    async getClientes() {
        return await this.request('/clientes');
    }

    async getCliente(id) {
        return await this.request(`/clientes/${id}`);
    }

    async createCliente(cliente) {
        return await this.request('/clientes', {
            method: 'POST',
            body: JSON.stringify(cliente)
        });
    }

    async updateCliente(id, cliente) {
        return await this.request(`/clientes/${id}`, {
            method: 'PUT',
            body: JSON.stringify(cliente)
        });
    }

    async deleteCliente(id) {
        return await this.request(`/clientes/${id}`, {
            method: 'DELETE'
        });
    }

    // ==================== ATENDIMENTOS ====================

    async getAtendimentos() {
        return await this.request('/atendimentos');
    }

    async createAtendimento(atendimento) {
        return await this.request('/atendimentos', {
            method: 'POST',
            body: JSON.stringify(atendimento)
        });
    }

    // ==================== CAIXA ====================

    async getCaixa() {
        return await this.request('/caixa');
    }

    async createMovimentoCaixa(movimento) {
        return await this.request('/caixa', {
            method: 'POST',
            body: JSON.stringify(movimento)
        });
    }

    // ==================== DESPESAS ====================

    async getDespesas() {
        return await this.request('/despesas');
    }

    async createDespesa(despesa) {
        return await this.request('/despesas', {
            method: 'POST',
            body: JSON.stringify(despesa)
        });
    }

    // ==================== RELATÓRIOS ====================

    async getRelatorioFinanceiro() {
        return await this.request('/relatorios/financeiro');
    }

    async getRelatorioSaldoClientes() {
        return await this.request('/relatorios/saldo-clientes');
    }

    // ==================== ESTATÍSTICAS ====================

    async getEstatisticas() {
        return await this.request('/estatisticas');
    }

    // ==================== HEALTH CHECK ====================

    async healthCheck() {
        const url = `${this.baseURL.replace('/api', '')}/api/health`;
        const response = await fetch(url);
        return await response.json();
    }
}

// Instância global
const apiClient = new APIClient();

// Exportar para uso global
if (typeof window !== 'undefined') {
    window.apiClient = apiClient;
}

// ==================== INTEGRAÇÃO COM LOADING SYSTEM ====================

/**
 * Wrapper para chamadas de API com loading automático
 */
async function apiCallWithLoading(button, apiFunction, successMessage = 'Sucesso!') {
    const loaderId = await loadingSystem.startButtonLoading(button, 'Processando', 2000);
    
    try {
        const result = await apiFunction();
        loadingSystem.stopButtonLoading(loaderId, true);
        
        if (successMessage) {
            setTimeout(() => alert(successMessage), 500);
        }
        
        return result;
    } catch (error) {
        loadingSystem.stopButtonLoading(loaderId, false);
        alert('Erro: ' + error.message);
        throw error;
    }
}

// ==================== EXEMPLO DE USO ====================

/*
// Em qualquer página do sistema:

// 1. Login com loading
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

// 2. Cadastrar cliente com loading
document.getElementById('btnSalvar').addEventListener('click', async function() {
    const cliente = {
        nome: document.getElementById('nome').value,
        telefone: document.getElementById('telefone').value,
        // ... outros campos
    };
    
    await apiCallWithLoading(
        this,
        () => apiClient.createCliente(cliente),
        'Cliente cadastrado com sucesso!'
    );
    
    carregarClientes(); // Atualizar lista
});

// 3. Carregar dados com loading fullscreen
async function carregarDados() {
    const loadingId = loadingSystem.showFullscreenLoading('Carregando dados...');
    
    try {
        const clientes = await apiClient.getClientes();
        const atendimentos = await apiClient.getAtendimentos();
        
        // Processar dados...
        
        loadingSystem.hideFullscreenLoading(loadingId);
    } catch (error) {
        loadingSystem.hideFullscreenLoading(loadingId);
        alert('Erro ao carregar dados: ' + error.message);
    }
}
*/
