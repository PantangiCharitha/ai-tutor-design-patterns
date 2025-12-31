import axios from 'axios';

// Create axios instance with base configuration
const api = axios.create({
  baseURL: 'http://localhost:8000/api',
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor for logging
api.interceptors.request.use(
  (config) => {
    console.log('Making request to:', config.url);
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor for error handling
api.interceptors.response.use(
  (response) => {
    return response;
  },
  (error) => {
    console.error('API Error:', error.response?.data || error.message);
    return Promise.reject(error);
  }
);

// API functions
export const patternAPI = {
  // Analyze problem statement
  analyzeProblem: async (problemStatement) => {
    try {
      const response = await api.post('/analyze', {
        problem_statement: problemStatement
      });
      return response.data;
    } catch (error) {
      throw new Error(error.response?.data?.detail || 'Failed to analyze problem statement');
    }
  },

  // Get all available patterns
  getPatterns: async () => {
    try {
      const response = await api.get('/patterns');
      return response.data;
    } catch (error) {
      throw new Error(error.response?.data?.detail || 'Failed to fetch patterns');
    }
  },

  // Health check
  healthCheck: async () => {
    try {
      const response = await api.get('/health', { baseURL: 'http://localhost:8000' });
      return response.data;
    } catch (error) {
      throw new Error('Backend server is not responding');
    }
  }
};

export default api;
