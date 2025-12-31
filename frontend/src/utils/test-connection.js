// Simple connection test script
import { patternAPI } from './api.js';

async function testConnection() {
  try {
    console.log('Testing API connection...');
    
    // Test health check
    const health = await patternAPI.healthCheck();
    console.log('✅ Health check:', health);
    
    // Test patterns endpoint
    const patterns = await patternAPI.getPatterns();
    console.log('✅ Patterns loaded:', patterns.patterns.length, 'patterns');
    
    // Test analysis
    const result = await patternAPI.analyzeProblem('I need to create only one instance of a logger');
    console.log('✅ Analysis successful:', result.recommendations[0].pattern_name);
    
  } catch (error) {
    console.error('❌ Connection failed:', error.message);
  }
}

// Run test
testConnection();
