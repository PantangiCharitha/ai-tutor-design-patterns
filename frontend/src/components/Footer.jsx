import React from 'react';

const Footer = () => {
  return (
    <footer className="bg-gray-800 text-white mt-16">
      <div className="container mx-auto px-4 py-8">
        <div className="text-center">
          <p className="text-sm opacity-75 mb-2">
            B.Tech 3rd-Year Capstone Project
          </p>
          <p className="text-lg font-semibold mb-4">
            AI Tutor for Software Design Patterns
          </p>
          
          <div className="flex justify-center space-x-6 text-sm opacity-75">
            <span>Powered by React + FastAPI</span>
            <span>•</span>
            <span>NLP-based Analysis</span>
            <span>•</span>
            <span>GoF Design Patterns</span>
          </div>
          
          <div className="mt-6 pt-6 border-t border-gray-700">
            <p className="text-xs opacity-50">
              © 2024 AI Tutor for Software Design Patterns. Educational Project.
            </p>
          </div>
        </div>
      </div>
    </footer>
  );
};

export default Footer;
