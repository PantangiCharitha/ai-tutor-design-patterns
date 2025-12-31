# User Guide

## AI Tutor for Software Design Patterns

### Overview
The AI Tutor for Software Design Patterns is an intelligent web application that helps students and developers identify appropriate design patterns for their software problems using Natural Language Processing (NLP) and rule-based classification.

---

## Getting Started

### Prerequisites
- Node.js 18+ (for frontend)
- Python 3.8+ (for backend)
- Git

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ai-tutor-design-patterns
   ```

2. **Start the Backend**
   ```bash
   cd backend
   pip install -r requirements.txt
   python main.py
   ```
   The backend will start on `http://localhost:8000`

3. **Start the Frontend**
   ```bash
   cd frontend
   npm install
   npm run dev
   ```
   The frontend will start on `http://localhost:3000`

4. **Access the Application**
   Open your browser and navigate to `http://localhost:3000`

---

## How to Use the Application

### 1. Enter Your Problem Statement

In the main interface, you'll see a text area labeled "Enter your software problem statement:". 

**Tips for effective problem statements:**
- Be specific about your design requirements
- Mention key constraints or requirements
- Include relevant technical details
- Describe the relationships between components

**Example problem statements:**
- "I need to ensure that only one instance of a database connection manager exists in my application."
- "I want to create different types of documents based on user input, and each subclass should decide which document type to instantiate."
- "When the stock price changes, I need to notify all registered investors automatically."

### 2. Analyze the Pattern

Click the **"Analyze Pattern"** button to submit your problem statement for analysis.

The system will:
- Process your text using NLP techniques
- Match keywords and indicator phrases
- Calculate confidence scores for each pattern
- Return the top 3 most relevant patterns

### 3. Review the Results

The results section displays:

#### Pattern Information
- **Pattern Name**: The recommended design pattern
- **Category**: Creational, Structural, or Behavioral
- **Confidence Score**: Percentage indicating how well the pattern matches (0-100%)

#### Explanation
A detailed description of what the pattern does and when to use it.

#### Key Indicators
The specific phrases or keywords from your problem statement that led to this recommendation.

#### Example Implementation
A code example showing how to implement the pattern in Python.

---

## Understanding the Results

### Confidence Scores
- **80-100%**: Strong match - Your problem statement clearly indicates this pattern
- **60-79%**: Good match - Several indicators suggest this pattern
- **40-59%**: Possible match - Some indicators present, but not conclusive
- **Below 40%**: Weak match - Limited evidence for this pattern

### Pattern Categories

#### Creational Patterns
Deal with object creation mechanisms, trying to create objects in a manner suitable to the situation.
- **Singleton**: Only one instance
- **Factory Method**: Create objects without specifying exact classes
- **Abstract Factory**: Families of related objects
- **Builder**: Complex object construction

#### Structural Patterns
Deal with object composition, forming large structures from individual objects.
- **Adapter**: Make incompatible interfaces work together
- **Decorator**: Add functionality dynamically
- **Facade**: Simplified interface to complex systems

#### Behavioral Patterns
Deal with communication between objects, what responsibilities objects have.
- **Observer**: Notify objects about state changes
- **Strategy**: Interchangeable algorithms
- **Command**: Encapsulate requests as objects

---

## Example Usage Scenarios

### Scenario 1: Database Connection Management
**Problem**: "I need to ensure that only one instance of a database connection manager exists in my application."

**Expected Result**: 
- **Pattern**: Singleton
- **Confidence**: 85%
- **Reason**: Keywords "only one instance" and "global access" strongly indicate Singleton

### Scenario 2: Notification System
**Problem**: "When the stock price changes, I need to notify all registered investors automatically."

**Expected Result**:
- **Pattern**: Observer
- **Confidence**: 90%
- **Reason**: "Notify all registered" and "when changes" indicate Observer pattern

### Scenario 3: Cross-Platform UI
**Problem**: "I need to create UI components that work on both Windows and macOS, with each platform having its own implementation."

**Expected Result**:
- **Pattern**: Abstract Factory
- **Confidence**: 75%
- **Reason**: "Different platforms" and "related families" suggest Abstract Factory

---

## Troubleshooting

### Common Issues

1. **No Recommendations Found**
   - **Cause**: Problem statement too vague or lacks specific indicators
   - **Solution**: Add more specific details about requirements and constraints

2. **Low Confidence Scores**
   - **Cause**: Mixed indicators or unclear requirements
   - **Solution**: Focus on the most important aspect of your problem

3. **Backend Connection Error**
   - **Cause**: Backend server not running
   - **Solution**: Ensure backend is running on port 8000

4. **Analysis Taking Too Long**
   - **Cause**: Server performance issues
   - **Solution**: Refresh the page and try again

### Getting Better Results

1. **Be Specific**: Instead of "I need to manage objects", say "I need to create different types of documents"

2. **Include Constraints**: Mention limitations like "only one instance" or "must be thread-safe"

3. **Describe Relationships**: Explain how components interact with each other

4. **Use Technical Terms**: Include relevant technical concepts

---

## Advanced Features

### API Access
For developers, the application provides a RESTful API. See the [API Documentation](./API_DOCUMENTATION.md) for details.

### Pattern Learning
The system includes 10+ Gang of Four (GoF) design patterns with detailed explanations and code examples.

### Real-time Analysis
Get instant feedback as you type with character counting and validation.

---

## Support and Feedback

If you encounter any issues or have suggestions for improvement:

1. Check the troubleshooting section above
2. Review the API documentation for technical details
3. Test with different problem statements to understand the system better

---

## Educational Purpose

This tool is designed as an educational aid for learning software design patterns. While it provides intelligent recommendations, always consider:

- The specific context of your application
- Performance implications
- Maintainability and readability
- Team expertise and familiarity

The recommendations should be used as a starting point for further research and learning, not as definitive answers for all design decisions.
