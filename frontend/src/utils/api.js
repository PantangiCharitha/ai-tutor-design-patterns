import axios from 'axios';

// Create axios instance with base configuration
const api = axios.create({
  baseURL: 'http://localhost:8002',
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
      console.error('Analysis error:', error);
      throw new Error(error.response?.data?.detail || 'Failed to analyze problem statement');
    }
  },

  // Get all available patterns
  getPatterns: async () => {
    try {
      const response = await api.get('/patterns');
      return response.data;
    } catch (error) {
      console.error('Patterns fetch error:', error);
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

// Authentication API functions
export const authAPI = {
  // Sign up new user
  signUp: async (userData) => {
    try {
      const response = await api.post('/api/auth/signup', userData);
      return response.data;
    } catch (error) {
      console.error('Signup error:', error);
      throw new Error(error.response?.data?.detail || 'Failed to create account');
    }
  },

  // Sign in user
  signIn: async (credentials) => {
    try {
      const response = await api.post('/api/auth/login', credentials);
      return response.data;
    } catch (error) {
      console.error('Signin error:', error);
      throw new Error(error.response?.data?.detail || 'Failed to sign in');
    }
  },

  // Get current user info
  getCurrentUser: async () => {
    try {
      const token = localStorage.getItem('access_token');
      if (!token) {
        throw new Error('No authentication token found');
      }
      
      const response = await api.get('/api/auth/me', {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });
      return response.data;
    } catch (error) {
      console.error('Get user error:', error);
      throw new Error(error.response?.data?.detail || 'Failed to get user information');
    }
  },

  // Logout user
  logout: async () => {
    try {
      const token = localStorage.getItem('access_token');
      if (token) {
        await api.post('/api/auth/logout', {}, {
          headers: {
            'Authorization': `Bearer ${token}`
          }
        });
      }
      localStorage.removeItem('access_token');
      localStorage.removeItem('user_info');
    } catch (error) {
      console.error('Logout error:', error);
      // Even if API call fails, clear local storage
      localStorage.removeItem('access_token');
      localStorage.removeItem('user_info');
    }
  }
};

export default api;
