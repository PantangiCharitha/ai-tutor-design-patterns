import React, { useState, useEffect } from 'react';
import './App.css';
import Header from './components/Header';
import Footer from './components/Footer';
import AuthHeader from './components/AuthHeader';
import SignIn from './components/SignIn';
import SimpleSignUp from './components/SimpleSignUp';
import WorkingAnalysis from './components/WorkingAnalysis';
import AnalysisForm from './components/AnalysisForm';
import ResultsDisplay from './components/ResultsDisplay';
import UserMenu from './components/UserMenu';
import { authAPI } from './utils/api';

function App() {
  const [analysisResult, setAnalysisResult] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const [currentUser, setCurrentUser] = useState(null);
  const [authView, setAuthView] = useState('signin'); // 'signin' or 'signup'

  // Check for existing authentication on app load
  useEffect(() => {
    const token = localStorage.getItem('access_token');
    const userInfo = localStorage.getItem('user_info');
    
    if (token && userInfo) {
      try {
        const user = JSON.parse(userInfo);
        setCurrentUser(user);
        setIsAuthenticated(true);
      } catch (error) {
        // Clear invalid data
        localStorage.removeItem('access_token');
        localStorage.removeItem('user_info');
      }
    }
  }, []);

  const handleSignIn = async (authResult) => {
    console.log('Sign in successful:', authResult);
    const { access_token, user } = authResult;
    
    // Store token and user info
    localStorage.setItem('access_token', access_token);
    localStorage.setItem('user_info', JSON.stringify(user));
    
    setCurrentUser(user);
    setIsAuthenticated(true);
  };

  const handleSignUp = async (user) => {
    console.log('Sign up successful:', user);
    // After successful signup, redirect to signin to get token
    setAuthView('signin');
  };

  const handleLogout = () => {
    localStorage.removeItem('access_token');
    localStorage.removeItem('user_info');
    setCurrentUser(null);
    setIsAuthenticated(false);
    setAnalysisResult(null);
  };

  const handleAnalysisComplete = (result) => {
    setAnalysisResult(result);
  };

  // If not authenticated, show auth pages
  if (!isAuthenticated) {
    return (
      <div className="min-h-screen bg-gray-50">
        <AuthHeader />
        {authView === 'signin' ? (
          <SignIn 
            onSignIn={handleSignIn} 
            onSwitchToSignUp={() => setAuthView('signup')} 
          />
        ) : (
          <SimpleSignUp 
            onSignUp={handleSignUp} 
            onSwitchToSignIn={() => setAuthView('signin')} 
          />
        )}
        <Footer />
      </div>
    );
  }

  // If authenticated, show main app
  return (
    <div className="min-h-screen bg-gray-50 flex flex-col">
      <Header user={currentUser}>
        <UserMenu user={currentUser} onLogout={handleLogout} />
      </Header>
      
      <main className="flex-grow">
        <div className="container mx-auto px-4 py-8">
          <div className="max-w-4xl mx-auto">
            {!analysisResult ? (
              <WorkingAnalysis 
                onAnalysisComplete={setAnalysisResult}
              />
            ) : (
              <div className="bg-white rounded-lg shadow-md p-6">
                <div className="flex justify-between items-center mb-4">
                  <h3 className="text-xl font-bold text-gray-900">Analysis Results</h3>
                  <button
                    onClick={() => setAnalysisResult(null)}
                    className="text-blue-600 hover:text-blue-500 text-sm font-medium"
                  >
                    Analyze Another Problem
                  </button>
                </div>
                
                {analysisResult.recommendations.map((rec, index) => (
                  <div key={index} className="border border-gray-200 rounded-lg p-4 mb-4">
                    <div className="flex items-center justify-between mb-2">
                      <h4 className="text-lg font-semibold text-blue-600">{rec.pattern_name}</h4>
                      <span className="bg-green-100 text-green-800 text-xs font-medium px-2.5 py-0.5 rounded">
                        {rec.category}
                      </span>
                    </div>
                    
                    <div className="mb-3">
                      <span className="text-sm text-gray-600">Confidence: </span>
                      <span className="text-sm font-medium text-gray-900">{rec.confidence_score}%</span>
                    </div>
                    
                    <div className="mb-3">
                      <h5 className="text-sm font-medium text-gray-700 mb-1">Explanation:</h5>
                      <p className="text-sm text-gray-600">{rec.explanation}</p>
                    </div>
                    
                    <div className="mb-3">
                      <h5 className="text-sm font-medium text-gray-700 mb-1">Example Code:</h5>
                      <pre className="bg-gray-50 p-3 rounded text-xs overflow-x-auto">
                        <code>{rec.example_code}</code>
                      </pre>
                    </div>
                    
                    <div>
                      <h5 className="text-sm font-medium text-gray-700 mb-1">Key Indicators:</h5>
                      <div className="flex flex-wrap gap-1">
                        {rec.key_indicators.map((indicator, idx) => (
                          <span key={idx} className="bg-blue-100 text-blue-800 text-xs font-medium px-2 py-1 rounded">
                            {indicator}
                          </span>
                        ))}
                      </div>
                    </div>
                  </div>
                ))}
                
                <div className="mt-4 pt-4 border-t border-gray-200">
                  <p className="text-xs text-gray-500">
                    Analysis completed at: {new Date(analysisResult.analysis_time).toLocaleString()}
                  </p>
                </div>
              </div>
            )}
          </div>
        </div>
      </main>
      
      <Footer />
    </div>
  );
}

export default App;
