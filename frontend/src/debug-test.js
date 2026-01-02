// Debug test for frontend
console.log('🔍 Debug Test Started');

// Test form data
const testFormData = {
  email: 'test@example.com',
  username: 'testuser',
  password: 'TestPass123'
};

console.log('📋 Test Form Data:', testFormData);

// Test API call
const testAPI = async () => {
  try {
    console.log('🔄 Making API call...');
    
    const response = await fetch('http://localhost:8000/api/auth/signup', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      'Accept': 'application/json',
      'Access-Control-Allow-Origin': '*'
      },
      body: JSON.stringify(testFormData)
    });
    
    console.log('📡 Response Status:', response.status);
    console.log('📡 Response Headers:', response.headers);
    
    const data = await response.json();
    console.log('📋 Response Data:', data);
    
    if (response.ok) {
      console.log('✅ Success!');
    } else {
      console.log('❌ Failed!');
    }
    
    return data;
  } catch (error) {
    console.error('💥 Error:', error);
    throw error;
  }
};

// Run test
testAPI();
