import React from 'react';

const ResultsDisplay = ({ analysisResult }) => {
  if (!analysisResult) {
    return (
      <div className="mt-8 bg-white rounded-lg shadow-md p-6">
        <h3 className="text-xl font-semibold text-gray-800 mb-4">
          Recommended Design Pattern
        </h3>
        <div className="text-gray-600 text-center py-8">
          <svg className="mx-auto h-12 w-12 text-gray-400 mb-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z" />
          </svg>
          Results will appear here after analysis...
        </div>
      </div>
    );
  }

  const { recommendations, analysis_time } = analysisResult;

  return (
    <div className="mt-8 bg-white rounded-lg shadow-md p-6">
      <div className="flex justify-between items-center mb-6">
        <h3 className="text-xl font-semibold text-gray-800">
          Recommended Design Patterns
        </h3>
        <span className="text-sm text-gray-500">
          Analysis completed in {analysis_time?.toFixed(2)}s
        </span>
      </div>

      {recommendations && recommendations.length > 0 ? (
        <div className="space-y-6">
          {recommendations.map((recommendation, index) => (
            <div 
              key={index} 
              className={`border rounded-lg p-5 ${
                index === 0 
                  ? 'border-blue-200 bg-blue-50' 
                  : 'border-gray-200 bg-gray-50'
              }`}
            >
              {/* Pattern Header */}
              <div className="flex justify-between items-start mb-3">
                <div>
                  <h4 className="text-lg font-semibold text-gray-800">
                    {recommendation.pattern_name}
                  </h4>
                  <span className={`inline-block px-2 py-1 text-xs font-medium rounded-full mt-1 ${
                    recommendation.category === 'Creational' 
                      ? 'bg-green-100 text-green-800'
                      : recommendation.category === 'Structural'
                      ? 'bg-blue-100 text-blue-800'
                      : 'bg-purple-100 text-purple-800'
                  }`}>
                    {recommendation.category}
                  </span>
                </div>
                <div className="text-right">
                  <div className="text-sm text-gray-600">Confidence</div>
                  <div className="text-lg font-semibold text-gray-800">
                    {(recommendation.confidence_score * 100).toFixed(1)}%
                  </div>
                </div>
              </div>

              {/* Confidence Bar */}
              <div className="mb-4">
                <div className="w-full bg-gray-200 rounded-full h-2">
                  <div 
                    className="bg-blue-600 h-2 rounded-full transition-all duration-300"
                    style={{ width: `${recommendation.confidence_score * 100}%` }}
                  ></div>
                </div>
              </div>

              {/* Explanation */}
              <div className="mb-4">
                <h5 className="font-medium text-gray-700 mb-2">Explanation:</h5>
                <p className="text-gray-600 leading-relaxed">
                  {recommendation.explanation}
                </p>
              </div>

              {/* Key Indicators */}
              {recommendation.key_indicators && recommendation.key_indicators.length > 0 && (
                <div className="mb-4">
                  <h5 className="font-medium text-gray-700 mb-2">Key Indicators Found:</h5>
                  <div className="flex flex-wrap gap-2">
                    {recommendation.key_indicators.map((indicator, idx) => (
                      <span 
                        key={idx}
                        className="px-2 py-1 bg-white border border-gray-300 text-gray-600 text-sm rounded-md"
                      >
                        {indicator}
                      </span>
                    ))}
                  </div>
                </div>
              )}

              {/* Example Code */}
              {recommendation.example_code && (
                <div>
                  <h5 className="font-medium text-gray-700 mb-2">Example Implementation:</h5>
                  <div className="bg-gray-900 rounded-md p-4 overflow-x-auto">
                    <pre className="text-sm text-gray-300 font-mono">
                      <code>{recommendation.example_code}</code>
                    </pre>
                  </div>
                </div>
              )}
            </div>
          ))}
        </div>
      ) : (
        <div className="text-center py-8 text-gray-600">
          <svg className="mx-auto h-12 w-12 text-gray-400 mb-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
          </svg>
          No design patterns could be identified for this problem statement.
          <p className="text-sm mt-2">Try providing more specific details about your design requirements.</p>
        </div>
      )}
    </div>
  );
};

export default ResultsDisplay;
