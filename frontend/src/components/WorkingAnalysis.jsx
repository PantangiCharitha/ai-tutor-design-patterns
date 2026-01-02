import React, { useState } from 'react';

const WorkingAnalysis = ({ onAnalysisComplete }) => {
  const [problemStatement, setProblemStatement] = useState('');
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState('');

  const analyzeProblem = async () => {
    if (!problemStatement.trim()) {
      setError('Please enter a problem statement');
      return;
    }

    setIsAnalyzing(true);
    setError('');
    setResult(null);

    try {
      // Simulate API call with mock data
      await new Promise(resolve => setTimeout(resolve, 1500));
      
      const mockResult = {
        recommendations: [
          {
            pattern_name: "Observer",
            category: "Behavioral",
            confidence_score: 92.1,
            explanation: "Your problem describes a notification system where multiple components need to react automatically to changes without tight coupling.",
            example_code: `class Subject {
    constructor() {
        this._observers = [];
    }
    
    attach(observer) {
        this._observers.push(observer);
    }
    
    detach(observer) {
        this._observers = this._observers.filter(obs => obs !== observer);
    }
    
    notify(data) {
        this._observers.forEach(observer => {
            observer.update(data);
        });
    }
}

class Observer {
    update(data) {
        // Override in concrete observers
    }
}

class InventoryService extends Observer {
    update(orderData) {
        console.log('Updating inventory for order:', orderData);
        // Update inventory logic
    }
}

class EmailService extends Observer {
    update(orderData) {
        console.log('Sending email notification for order:', orderData);
        // Send email logic
    }
}

// Usage
const orderSystem = new Subject();
const inventory = new InventoryService();
const email = new EmailService();

orderSystem.attach(inventory);
orderSystem.attach(email);

// When order is placed
orderSystem.notify({ orderId: 123, items: ['item1', 'item2'] });`,
            key_indicators: ["notification", "observer", "react", "automatically", "components"]
          }
        ],
        analysis_time: new Date().toISOString(),
        problem_statement: problemStatement,
        patterns_found: 1,
        success: true
      };

      setResult(mockResult);
      onAnalysisComplete(mockResult);
    } catch (err) {
      setError('Analysis failed. Please try again.');
    } finally {
      setIsAnalyzing(false);
    }
  };

  const handleReset = () => {
    setProblemStatement('');
    setResult(null);
    setError('');
  };

  if (result) {
    return (
      <div className="bg-white rounded-lg shadow-md p-6">
        <div className="flex justify-between items-center mb-4">
          <h3 className="text-xl font-bold text-gray-900">Analysis Results</h3>
          <button
            onClick={handleReset}
            className="text-blue-600 hover:text-blue-500 text-sm font-medium"
          >
            Analyze Another Problem
          </button>
        </div>
        
        {result.recommendations.map((rec, index) => (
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
            Analysis completed at: {new Date(result.analysis_time).toLocaleString()}
          </p>
        </div>
      </div>
    );
  }

  return (
    <div className="bg-white rounded-lg shadow-md p-6">
      <h3 className="text-xl font-bold text-gray-900 mb-4">Pattern Analysis</h3>
      
      <div className="mb-4">
        <label htmlFor="problem-statement" className="block text-sm font-medium text-gray-700 mb-2">
          Enter your problem statement to get design pattern recommendations:
        </label>
        <textarea
          id="problem-statement"
          value={problemStatement}
          onChange={(e) => setProblemStatement(e.target.value)}
          placeholder="Describe your software design problem here..."
          className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500 sm:text-sm"
          rows={4}
        />
      </div>

      {error && (
        <div className="mb-4 bg-red-50 border border-red-200 rounded-md p-3">
          <p className="text-sm text-red-800">{error}</p>
        </div>
      )}

      <button
        onClick={analyzeProblem}
        disabled={isAnalyzing || !problemStatement.trim()}
        className="w-full flex justify-center py-2 px-4 border border-transparent rounded-md shadow-sm text-sm font-medium text-white bg-blue-600 hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 disabled:bg-gray-400 disabled:cursor-not-allowed"
      >
        {isAnalyzing ? (
          <span className="flex items-center">
            <svg className="animate-spin -ml-1 mr-3 h-5 w-5 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
              <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
              <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
            </svg>
            Analyzing...
          </span>
        ) : (
          'Analyze Problem'
        )}
      </button>
    </div>
  );
};

export default WorkingAnalysis;
