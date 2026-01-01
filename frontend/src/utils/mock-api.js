// Mock API for testing when backend is not running
const mockAPI = {
  // Mock signup
  signUp: async (userData) => {
    console.log('🔧 Mock signup called with:', userData);
    
    // Simulate API delay
    await new Promise(resolve => setTimeout(resolve, 1000));
    
    // Simulate validation
    if (!userData.email || !userData.username || !userData.password) {
      throw new Error('All fields are required');
    }
    
    if (userData.password.length < 8) {
      throw new Error('Password must be at least 8 characters long');
    }
    
    // Return mock user data
    const mockUser = {
      id: 1,
      email: userData.email,
      username: userData.username,
      full_name: userData.full_name || null
    };
    
    console.log('✅ Mock signup successful:', mockUser);
    return mockUser;
  },

  // Mock signin
  signIn: async (credentials) => {
    console.log('🔧 Mock signin called with:', credentials);
    
    // Simulate API delay
    await new Promise(resolve => setTimeout(resolve, 1000));
    
    // Simulate validation
    if (!credentials.email || !credentials.password) {
      throw new Error('Email and password are required');
    }
    
    if (credentials.email === 'test@example.com' && credentials.password === 'TestPass123') {
      const mockResult = {
        access_token: 'mock_token_123456',
        token_type: 'bearer',
        expires_in: 1800,
        user: {
          id: 1,
          email: 'test@example.com',
          username: 'testuser',
          full_name: 'Test User'
        }
      };
      
      console.log('✅ Mock signin successful:', mockResult);
      return mockResult;
    } else {
      throw new Error('Incorrect email or password. Use test@example.com / TestPass123');
    }
  },

  // Mock health check
  healthCheck: async () => {
    await new Promise(resolve => setTimeout(resolve, 500));
    return { status: 'healthy', message: 'Mock API is working!' };
  }
};

export default mockAPI;
