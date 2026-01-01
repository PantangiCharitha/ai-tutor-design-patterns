import React from 'react';

const Header = ({ user, children }) => {
  return (
    <header className="bg-gradient-to-r from-blue-600 to-purple-600 text-white">
      <div className="container mx-auto px-4 py-8">
        <div className="flex justify-between items-center">
          <div className="text-center flex-1">
            <h1 className="text-4xl font-bold mb-2">
              AI Tutor for Software Design Patterns
            </h1>
            <p className="text-lg opacity-90 max-w-3xl mx-auto">
              Get intelligent recommendations for design patterns based on your problem statements using advanced NLP analysis
            </p>
          </div>
          
          {user && children && (
            <div className="ml-8">
              {children}
            </div>
          )}
        </div>
        
        {/* Feature Pills */}
        <div className="flex justify-center mt-6 flex-wrap gap-2">
          <span className="px-3 py-1 bg-white/20 rounded-full text-sm backdrop-blur-sm">
            10+ GoF Patterns
          </span>
          <span className="px-3 py-1 bg-white/20 rounded-full text-sm backdrop-blur-sm">
            NLP Analysis
          </span>
          <span className="px-3 py-1 bg-white/20 rounded-full text-sm backdrop-blur-sm">
            Code Examples
          </span>
          <span className="px-3 py-1 bg-white/20 rounded-full text-sm backdrop-blur-sm">
            Confidence Scoring
          </span>
          <span className="px-3 py-1 bg-white/20 rounded-full text-sm backdrop-blur-sm">
            User Accounts
          </span>
        </div>
      </div>
    </header>
  );
};

export default Header;
