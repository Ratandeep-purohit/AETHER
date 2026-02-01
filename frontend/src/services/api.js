import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

const api = axios.create({
    baseURL: API_BASE_URL,
    headers: {
        'Content-Type': 'application/json',
    },
})

// API functions
export const burnoutAPI = {
    // Get burnout prediction
    predict: async (assessmentData) => {
        const response = await api.post('/api/v1/predict/current', assessmentData)
        return response.data
    },

    // Get AI insights
    getInsights: async (assessmentData) => {
        const response = await api.post('/api/v1/insights/generate', assessmentData)
        return response.data
    },

    // Get SHAP explanation
    getSHAP: async (assessmentData) => {
        const response = await api.post('/api/v1/insights/shap', assessmentData)
        return response.data
    },

    // Get comprehensive report
    getReport: async (assessmentData) => {
        const response = await api.post('/api/v1/report/comprehensive', assessmentData)
        return response.data
    },

    // Health check
    healthCheck: async () => {
        const response = await api.get('/health')
        return response.data
    },
}

export default api
