import React, { useState, useEffect } from 'react';
import './App.css';
import Header from './components/Header';
import Footer from './components/Footer';
import AuthHeader from './components/AuthHeader';
import SignIn from './components/SignIn';
import SimpleSignUp from './components/SimpleSignUp';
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
            <AnalysisForm 
              onAnalysisComplete={handleAnalysisComplete}
              isLoading={isLoading}
              setIsLoading={setIsLoading}
            />
            
            <ResultsDisplay analysisResult={analysisResult} />
          </div>
        </div>
      </main>
      
      <Footer />
    </div>
  );
}

export default App;
