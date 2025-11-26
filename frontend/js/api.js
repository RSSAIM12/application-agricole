class AgriSmartAPI {
    constructor() {
        this.baseURL = 'http://localhost:5000/api';
    }

    async makeRequest(endpoint, options = {}) {
        const token = await authManager.getAuthToken();
        
        const config = {
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${token}`
            },
            ...options
        };

        try {
            const response = await fetch(`${this.baseURL}${endpoint}`, config);
            return await response.json();
        } catch (error) {
            console.error('API Error:', error);
            return { status: 'error', message: 'Erreur de connexion' };
        }
    }

    async predict(analysisData) {
        return await this.makeRequest('/predict', {
            method: 'POST',
            body: JSON.stringify(analysisData)
        });
    }

    async getAnalyses() {
        return await this.makeRequest('/analyses');
    }

    async getWeather(city) {
        return await this.makeRequest(`/weather/${city}`);
    }

    async healthCheck() {
        return await this.makeRequest('/health');
    }
}

window.agriSmartAPI = new AgriSmartAPI();