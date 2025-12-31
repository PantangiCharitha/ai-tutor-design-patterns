import pytest
from app.services.pattern_analyzer import PatternAnalyzer
from app.models.pattern import PatternCategory

class TestPatternAnalyzer:
    """Test cases for PatternAnalyzer service"""
    
    def setup_method(self):
        """Setup method to create analyzer instance before each test"""
        self.analyzer = PatternAnalyzer()
    
    def test_singleton_pattern_detection(self):
        """Test Singleton pattern detection with clear indicators"""
        problem_statement = "I need to ensure that only one instance of a database connection manager exists in my application."
        recommendations = self.analyzer.analyze(problem_statement)
        
        assert len(recommendations) > 0
        top_recommendation = recommendations[0]
        assert top_recommendation.pattern_name == "Singleton"
        assert top_recommendation.category == PatternCategory.CREATIONAL
        assert top_recommendation.confidence_score > 0.5
    
    def test_factory_method_pattern_detection(self):
        """Test Factory Method pattern detection"""
        problem_statement = "I want to create different types of documents based on user input, and each subclass should decide which document type to instantiate."
        recommendations = self.analyzer.analyze(problem_statement)
        
        assert len(recommendations) > 0
        pattern_names = [rec.pattern_name for rec in recommendations]
        assert "Factory Method" in pattern_names
    
    def test_observer_pattern_detection(self):
        """Test Observer pattern detection"""
        problem_statement = "When the stock price changes, I need to notify all registered investors automatically."
        recommendations = self.analyzer.analyze(problem_statement)
        
        assert len(recommendations) > 0
        pattern_names = [rec.pattern_name for rec in recommendations]
        assert "Observer" in pattern_names
    
    def test_adapter_pattern_detection(self):
        """Test Adapter pattern detection"""
        problem_statement = "I need to integrate a third-party payment library that has a different interface than my existing payment system."
        recommendations = self.analyzer.analyze(problem_statement)
        
        assert len(recommendations) > 0
        pattern_names = [rec.pattern_name for rec in recommendations]
        assert "Adapter" in pattern_names
    
    def test_empty_problem_statement(self):
        """Test handling of empty problem statement"""
        recommendations = self.analyzer.analyze("")
        
        # Should return empty list for empty input
        assert len(recommendations) == 0
    
    def test_vague_problem_statement(self):
        """Test handling of vague problem statement"""
        recommendations = self.analyzer.analyze("I need to build a simple application.")
        
        # Should return empty or very low confidence recommendations
        assert len(recommendations) == 0 or all(rec.confidence_score < 0.2 for rec in recommendations)
    
    def test_get_all_patterns(self):
        """Test getting all available patterns"""
        patterns = self.analyzer.get_all_patterns()
        
        assert len(patterns) > 0
        pattern_names = [p["name"] for p in patterns]
        
        # Check that major patterns are included
        expected_patterns = ["Singleton", "Factory Method", "Observer", "Adapter", "Strategy"]
        for pattern in expected_patterns:
            assert pattern in pattern_names
    
    def test_confidence_score_calculation(self):
        """Test that confidence scores are within valid range"""
        problem_statement = "I need to create a single global instance of a logger that can be accessed from anywhere in the application."
        recommendations = self.analyzer.analyze(problem_statement)
        
        for rec in recommendations:
            assert 0 <= rec.confidence_score <= 1.0
    
    def test_pattern_categories(self):
        """Test that patterns have correct categories"""
        recommendations = self.analyzer.analyze("I need to create objects and manage their lifecycle.")
        
        for rec in recommendations:
            assert rec.category in [PatternCategory.CREATIONAL, PatternCategory.STRUCTURAL, PatternCategory.BEHAVIORAL]
    
    def test_recommendation_ordering(self):
        """Test that recommendations are ordered by confidence score (descending)"""
        problem_statement = "I need to ensure only one instance exists and also notify observers when state changes."
        recommendations = self.analyzer.analyze(problem_statement)
        
        if len(recommendations) > 1:
            for i in range(len(recommendations) - 1):
                assert recommendations[i].confidence_score >= recommendations[i + 1].confidence_score

if __name__ == "__main__":
    pytest.main([__file__])
