// Test API calls directly
import axios from 'axios';

const testAPI = {
  // Test signup directly
  testSignup: async () => {
    try {
      const response = await axios.post('http://localhost:8000/api/auth/signup', {
        email: 'test@example.com',
        username: 'testuser',
        password: 'TestPass123'
      });
      console.log('✅ Direct signup test successful:', response.data);
      return response.data;
    } catch (error) {
      console.error('❌ Direct signup test failed:', error.response?.data || error.message);
      throw error;
    }
  },

  // Test health check
  testHealth: async () => {
    try {
      const response = await axios.get('http://localhost:8000/health');
      console.log('✅ Health check successful:', response.data);
      return response.data;
    } catch (error) {
      console.error('❌ Health check failed:', error.message);
      throw error;
    }
  }
};

// Run tests
export const runTests = async () => {
  console.log('🔍 Testing API connections...');
  
  try {
    await testAPI.testHealth();
    await testAPI.testSignup();
    console.log('🎉 All tests passed!');
  } catch (error) {
    console.error('💥 Tests failed:', error);
  }
};

export default testAPI;
