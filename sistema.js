// SISTEMA EMPRESARIAL - API JAVASCRIPT
// Versão 1.0 - Sistema Real para Produção

class SistemaEmpresa {
    constructor() {
        this.prefix = 'sistema_';
    }
    
    // ===== AUTENTICAÇÃO =====
    getUser() {
        return JSON.parse(localStorage.getItem(this.prefix + 'user'));
    }
    
    logout() {
        localStorage.removeItem(this.prefix + 'user');
        window.location.href = 'index-empresa.html';
    }
    
    verificarAuth() {
        const user = this.getUser();
        if (!user) {
            window.location.href = 'index-empresa.html';
            return null;
        }
        return user;
    }
    
    // ===== CLIENTES =====
    getClientes() {
        return JSON.parse(localStorage.getItem(this.prefix + 'clientes') || '[]');
    }
    
    salvarCliente(cliente) {
        const clientes = this.getClientes();
        if (!cliente.id) {
            cliente.id = Date.now().toString();
            cliente.dataCadastro = new Date().toISOString();
        }
        const index = clientes.findIndex(c => c.id === cliente.id);
        if (index >= 0) {
            clientes[index] = cliente;
        } else {
            clientes.push(cliente);
        }
        localStorage.setItem(this.prefix + 'clientes', JSON.stringify(clientes));
        return cliente;
    }
    
    excluirCliente(id) {
        const clientes = this.getClientes().filter(c => c.id !== id);
        localStorage.setItem(this.prefix + 'clientes', JSON.stringify(clientes));
    }
    
    // ===== CAIXA =====
    getMovimentos() {
        return JSON.parse(localStorage.getItem(this.prefix + 'movimentos') || '[]');
    }
    
    salvarMovimento(movimento) {
        const movimentos = this.getMovimentos();
        if (!movimento.id) {
            movimento.id = Date.now().toString();
            movimento.data = new Date().toISOString();
        }
        movimentos.push(movimento);
        localStorage.setItem(this.prefix + 'movimentos', JSON.stringify(movimentos));
        return movimento;
    }
    
    getSaldo() {
        const movimentos = this.getMovimentos();
        return movimentos.reduce((total, m) => {
            return total + (m.tipo === 'entrada' ? m.valor : -m.valor);
        }, 0);
    }
    
    // ===== AGENDAMENTOS =====
    getAgendamentos() {
        return JSON.parse(localStorage.getItem(this.prefix + 'agendamentos') || '[]');
    }
    
    salvarAgendamento(agendamento) {
        const agendamentos = this.getAgendamentos();
        if (!agendamento.id) {
            agendamento.id = Date.now().toString();
        }
        const index = agendamentos.findIndex(a => a.id === agendamento.id);
        if (index >= 0) {
            agendamentos[index] = agendamento;
        } else {
            agendamentos.push(agendamento);
        }
        localStorage.setItem(this.prefix + 'agendamentos', JSON.stringify(agendamentos));
        return agendamento;
    }
    
    excluirAgendamento(id) {
        const agendamentos = this.getAgendamentos().filter(a => a.id !== id);
        localStorage.setItem(this.prefix + 'agendamentos', JSON.stringify(agendamentos));
    }
    
    // ===== ESTATÍSTICAS =====
    getEstatisticas() {
        const clientes = this.getClientes();
        const movimentos = this.getMovimentos();
        const agendamentos = this.getAgendamentos();
        const hoje = new Date().toISOString().split('T')[0];
        
        // Receita do mês
        const mesAtual = new Date().getMonth();
        const receitaMes = movimentos
            .filter(m => {
                const dataMov = new Date(m.data);
                return m.tipo === 'entrada' && dataMov.getMonth() === mesAtual;
            })
            .reduce((total, m) => total + m.valor, 0);
        
        // Despesa do mês
        const despesaMes = movimentos
            .filter(m => {
                const dataMov = new Date(m.data);
                return m.tipo === 'saida' && dataMov.getMonth() === mesAtual;
            })
            .reduce((total, m) => total + m.valor, 0);
        
        return {
            totalClientes: clientes.length,
            agendamentosHoje: agendamentos.filter(a => a.data === hoje).length,
            receitaMes: receitaMes,
            despesaMes: despesaMes,
            saldoAtual: this.getSaldo()
        };
    }
    
    // ===== RELATÓRIOS =====
    getMovimentosMes(mes, ano) {
        return this.getMovimentos().filter(m => {
            const data = new Date(m.data);
            return data.getMonth() === mes && data.getFullYear() === ano;
        });
    }
    
    getAgendamentosDia(data) {
        return this.getAgendamentos().filter(a => a.data === data);
    }
    
    // ===== BACKUP =====
    exportarDados() {
        const dados = {
            clientes: this.getClientes(),
            movimentos: this.getMovimentos(),
            agendamentos: this.getAgendamentos(),
            dataBackup: new Date().toISOString()
        };
        
        const json = JSON.stringify(dados, null, 2);
        const blob = new Blob([json], { type: 'application/json' });
        const url = URL.createObjectURL(blob);
        const link = document.createElement('a');
        link.href = url;
        link.download = 'backup_' + new Date().toISOString().split('T')[0] + '.json';
        link.click();
        URL.revokeObjectURL(url);
    }
    
    importarDados(jsonString) {
        try {
            const dados = JSON.parse(jsonString);
            if (dados.clientes) localStorage.setItem(this.prefix + 'clientes', JSON.stringify(dados.clientes));
            if (dados.movimentos) localStorage.setItem(this.prefix + 'movimentos', JSON.stringify(dados.movimentos));
            if (dados.agendamentos) localStorage.setItem(this.prefix + 'agendamentos', JSON.stringify(dados.agendamentos));
            return true;
        } catch (e) {
            return false;
        }
    }
}

// Instância global
const sistema = new SistemaEmpresa();

// Funções utilitárias
function formatarMoeda(valor) {
    return new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL' }).format(valor);
}

function formatarData(data) {
    return new Date(data).toLocaleDateString('pt-BR');
}

function formatarDataHora(data) {
    return new Date(data).toLocaleString('pt-BR');
}

function mostrarNotificacao(mensagem, tipo = 'success') {
    const cores = {
        success: '#10b981',
        error: '#ef4444',
        info: '#3b82f6'
    };
    
    const div = document.createElement('div');
    div.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: ${cores[tipo]};
        color: white;
        padding: 15px 20px;
        border-radius: 8px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        z-index: 10000;
        animation: slideIn 0.3s ease;
    `;
    div.textContent = mensagem;
    document.body.appendChild(div);
    
    setTimeout(() => {
        div.style.animation = 'slideOut 0.3s ease';
        setTimeout(() => div.remove(), 300);
    }, 3000);
}

// Estilos de animação
const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from { transform: translateX(100%); opacity: 0; }
        to { transform: translateX(0); opacity: 1; }
    }
    @keyframes slideOut {
        from { transform: translateX(0); opacity: 1; }
        to { transform: translateX(100%); opacity: 0; }
    }
`;
document.head.appendChild(style);
