/**
 * LOADING SYSTEM - Sistema de Loading com Porcentagem
 * Adiciona loading em todos os botões e ações do sistema
 */

class LoadingSystem {
    constructor() {
        this.loaders = new Map();
        this.initStyles();
    }

    initStyles() {
        if (document.getElementById('loading-system-styles')) return;
        
        const style = document.createElement('style');
        style.id = 'loading-system-styles';
        style.textContent = `
            .btn-loading {
                position: relative;
                pointer-events: none;
                opacity: 0.7;
            }

            .btn-loading-spinner {
                display: inline-block;
                width: 16px;
                height: 16px;
                border: 2px solid rgba(255,255,255,0.3);
                border-top-color: white;
                border-radius: 50%;
                animation: spin 0.8s linear infinite;
                margin-right: 8px;
                vertical-align: middle;
            }

            .btn-loading-percent {
                font-size: 12px;
                margin-left: 5px;
                font-weight: 600;
            }

            @keyframes spin {
                to { transform: rotate(360deg); }
            }

            .loading-overlay {
                position: fixed;
                top: 0;
                left: 0;
                width: 100%;
                height: 100%;
                background: rgba(0, 0, 0, 0.7);
                display: flex;
                align-items: center;
                justify-content: center;
                z-index: 9999;
            }

            .loading-content {
                background: white;
                padding: 30px;
                border-radius: 12px;
                text-align: center;
                min-width: 300px;
            }

            .loading-spinner-large {
                width: 50px;
                height: 50px;
                border: 4px solid #e5e7eb;
                border-top-color: #667eea;
                border-radius: 50%;
                animation: spin 1s linear infinite;
                margin: 0 auto 20px;
            }

            .loading-text {
                font-size: 16px;
                color: #333;
                margin-bottom: 10px;
            }

            .loading-percent-large {
                font-size: 24px;
                font-weight: 700;
                color: #667eea;
            }

            .loading-bar {
                width: 100%;
                height: 8px;
                background: #e5e7eb;
                border-radius: 4px;
                overflow: hidden;
                margin-top: 15px;
            }

            .loading-bar-fill {
                height: 100%;
                background: linear-gradient(90deg, #667eea, #764ba2);
                transition: width 0.3s ease;
            }
        `;
        document.head.appendChild(style);
    }

    async startButtonLoading(button, text = 'Carregando', duration = 2000) {
        if (!button) return;

        const originalContent = button.innerHTML;
        const buttonId = Date.now().toString();
        
        button.classList.add('btn-loading');
        button.disabled = true;

        let percent = 0;
        const interval = 50;
        const increment = (interval / duration) * 100;

        const updateButton = () => {
            button.innerHTML = `
                <span class="btn-loading-spinner"></span>
                ${text}
                <span class="btn-loading-percent">${Math.min(100, Math.round(percent))}%</span>
            `;
        };

        updateButton();

        const intervalId = setInterval(() => {
            percent += increment;
            if (percent >= 100) {
                clearInterval(intervalId);
            }
            updateButton();
        }, interval);

        this.loaders.set(buttonId, {
            button,
            originalContent,
            intervalId
        });

        return buttonId;
    }

    stopButtonLoading(buttonId, success = true) {
        const loader = this.loaders.get(buttonId);
        if (!loader) return;

        const { button, originalContent, intervalId } = loader;
        
        clearInterval(intervalId);
        
        if (success) {
            button.innerHTML = `<i class="fas fa-check"></i> Concluído!`;
            setTimeout(() => {
                button.innerHTML = originalContent;
                button.classList.remove('btn-loading');
                button.disabled = false;
            }, 1000);
        } else {
            button.innerHTML = `<i class="fas fa-times"></i> Erro`;
            setTimeout(() => {
                button.innerHTML = originalContent;
                button.classList.remove('btn-loading');
                button.disabled = false;
            }, 1500);
        }

        this.loaders.delete(buttonId);
    }

    showFullscreenLoading(text = 'Processando...') {
        const overlay = document.createElement('div');
        overlay.id = 'fullscreen-loading';
        overlay.className = 'loading-overlay';
        overlay.innerHTML = `
            <div class="loading-content">
                <div class="loading-spinner-large"></div>
                <div class="loading-text">${text}</div>
                <div class="loading-percent-large">0%</div>
                <div class="loading-bar">
                    <div class="loading-bar-fill" style="width: 0%"></div>
                </div>
            </div>
        `;
        document.body.appendChild(overlay);

        let percent = 0;
        const intervalId = setInterval(() => {
            percent += 2;
            if (percent >= 100) {
                clearInterval(intervalId);
                percent = 100;
            }
            
            const percentEl = overlay.querySelector('.loading-percent-large');
            const barFill = overlay.querySelector('.loading-bar-fill');
            
            if (percentEl) percentEl.textContent = `${percent}%`;
            if (barFill) barFill.style.width = `${percent}%`;
        }, 50);

        return intervalId;
    }

    hideFullscreenLoading(intervalId) {
        if (intervalId) clearInterval(intervalId);
        
        const overlay = document.getElementById('fullscreen-loading');
        if (overlay) {
            const barFill = overlay.querySelector('.loading-bar-fill');
            const percentEl = overlay.querySelector('.loading-percent-large');
            
            if (barFill) barFill.style.width = '100%';
            if (percentEl) percentEl.textContent = '100%';
            
            setTimeout(() => {
                overlay.remove();
            }, 500);
        }
    }
}

// Instância global
const loadingSystem = new LoadingSystem();

// Exportar para uso global
if (typeof window !== 'undefined') {
    window.loadingSystem = loadingSystem;
}
