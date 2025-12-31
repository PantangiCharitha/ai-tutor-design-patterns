import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import '@testing-library/jest-dom';
import AnalysisForm from '../AnalysisForm';

// Mock the API module
jest.mock('../../utils/api', () => ({
  patternAPI: {
    analyzeProblem: jest.fn(),
  },
}));

describe('AnalysisForm Component', () => {
  const mockOnAnalysisComplete = jest.fn();
  const mockSetIsLoading = jest.fn();

  beforeEach(() => {
    jest.clearAllMocks();
  });

  test('renders form elements correctly', () => {
    render(
      <AnalysisForm 
        onAnalysisComplete={mockOnAnalysisComplete}
        isLoading={false}
        setIsLoading={mockSetIsLoading}
      />
    );

    expect(screen.getByLabelText(/enter your software problem statement/i)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /analyze pattern/i })).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /clear/i })).toBeInTheDocument();
  });

  test('shows character count', () => {
    render(
      <AnalysisForm 
        onAnalysisComplete={mockOnAnalysisComplete}
        isLoading={false}
        setIsLoading={mockSetIsLoading}
      />
    );

    const textarea = screen.getByLabelText(/enter your software problem statement/i);
    fireEvent.change(textarea, { target: { value: 'test input' } });
    
    expect(screen.getByText('11 characters')).toBeInTheDocument();
  });

  test('validates empty input', async () => {
    render(
      <AnalysisForm 
        onAnalysisComplete={mockOnAnalysisComplete}
        isLoading={false}
        setIsLoading={mockSetIsLoading}
      />
    );

    const submitButton = screen.getByRole('button', { name: /analyze pattern/i });
    fireEvent.click(submitButton);

    expect(screen.getByText(/please enter a problem statement/i)).toBeInTheDocument();
  });

  test('submits form successfully', async () => {
    const mockResponse = {
      success: true,
      recommendations: [
        {
          pattern_name: 'Singleton',
          category: 'Creational',
          explanation: 'Test explanation',
          example_code: 'test code',
          confidence_score: 0.85,
          key_indicators: ['single instance']
        }
      ],
      processed_text: 'test input',
      analysis_time: 0.5
    };

    const { patternAPI } = require('../../utils/api');
    patternAPI.analyzeProblem.mockResolvedValue(mockResponse);

    render(
      <AnalysisForm 
        onAnalysisComplete={mockOnAnalysisComplete}
        isLoading={false}
        setIsLoading={mockSetIsLoading}
      />
    );

    const textarea = screen.getByLabelText(/enter your software problem statement/i);
    const submitButton = screen.getByRole('button', { name: /analyze pattern/i });

    fireEvent.change(textarea, { target: { value: 'test input' } });
    fireEvent.click(submitButton);

    expect(mockSetIsLoading).toHaveBeenCalledWith(true);

    await waitFor(() => {
      expect(patternAPI.analyzeProblem).toHaveBeenCalledWith('test input');
    });

    await waitFor(() => {
      expect(mockOnAnalysisComplete).toHaveBeenCalledWith(mockResponse);
    });

    await waitFor(() => {
      expect(mockSetIsLoading).toHaveBeenCalledWith(false);
    });
  });

  test('handles API error', async () => {
    const { patternAPI } = require('../../utils/api');
    patternAPI.analyzeProblem.mockRejectedValue(new Error('API Error'));

    render(
      <AnalysisForm 
        onAnalysisComplete={mockOnAnalysisComplete}
        isLoading={false}
        setIsLoading={mockSetIsLoading}
      />
    );

    const textarea = screen.getByLabelText(/enter your software problem statement/i);
    const submitButton = screen.getByRole('button', { name: /analyze pattern/i });

    fireEvent.change(textarea, { target: { value: 'test input' } });
    fireEvent.click(submitButton);

    await waitFor(() => {
      expect(screen.getByText(/api error/i)).toBeInTheDocument();
    });

    expect(mockSetIsLoading).toHaveBeenCalledWith(false);
  });

  test('disables form when loading', () => {
    render(
      <AnalysisForm 
        onAnalysisComplete={mockOnAnalysisComplete}
        isLoading={true}
        setIsLoading={mockSetIsLoading}
      />
    );

    const textarea = screen.getByLabelText(/enter your software problem statement/i);
    const submitButton = screen.getByRole('button', { name: /analyzing/i });

    expect(textarea).toBeDisabled();
    expect(submitButton).toBeDisabled();
    expect(screen.getByText(/analyzing/i)).toBeInTheDocument();
  });

  test('clear button works correctly', () => {
    render(
      <AnalysisForm 
        onAnalysisComplete={mockOnAnalysisComplete}
        isLoading={false}
        setIsLoading={mockSetIsLoading}
      />
    );

    const textarea = screen.getByLabelText(/enter your software problem statement/i);
    const clearButton = screen.getByRole('button', { name: /clear/i });

    fireEvent.change(textarea, { target: { value: 'test input' } });
    expect(textarea.value).toBe('test input');

    fireEvent.click(clearButton);

    expect(textarea.value).toBe('');
    expect(mockOnAnalysisComplete).toHaveBeenCalledWith(null);
  });
});
