from typing import List
from app.models.pattern import PatternRecommendation, PatternCategory
import re
import json

class PatternAnalyzer:
    """
    Analyzes problem statements and recommends design patterns
    using rule-based classification and keyword matching.
    """
    
    def __init__(self):
        self.patterns = self._load_patterns()
    
    def _load_patterns(self) -> dict:
        """Load design patterns definitions and rules"""
        return {
            # Creational Patterns
            "Singleton": {
                "category": PatternCategory.CREATIONAL,
                "keywords": ["single", "one", "only", "instance", "global", "access", "unique", "shared"],
                "indicators": ["only one instance", "global access point", "resource management", "configuration"],
                "explanation": "Ensures a class has only one instance and provides a global point of access to it.",
                "example": """class Singleton:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if not hasattr(self, 'initialized'):
            self.initialized = True"""
            },
            "Factory Method": {
                "category": PatternCategory.CREATIONAL,
                "keywords": ["create", "make", "build", "construct", "instantiate", "factory", "subclass"],
                "indicators": ["creating objects", "decouple creation", "subclass decides", "flexible creation"],
                "explanation": "Defines an interface for creating an object but lets subclasses decide which class to instantiate.",
                "example": """from abc import ABC, abstractmethod

class Creator(ABC):
    @abstractmethod
    def factory_method(self):
        pass
    
    def some_operation(self):
        product = self.factory_method()
        return product.operation()"""
            },
            "Abstract Factory": {
                "category": PatternCategory.CREATIONAL,
                "keywords": ["family", "related", "products", "platform", "theme", "multiple", "compatible"],
                "indicators": ["multiple products", "related families", "platform specific", "consistent theme"],
                "explanation": "Provides an interface for creating families of related objects without specifying their concrete classes.",
                "example": """from abc import ABC, abstractmethod

class AbstractFactory(ABC):
    @abstractmethod
    def create_product_a(self):
        pass
    
    @abstractmethod
    def create_product_b(self):
        pass"""
            },
            "Builder": {
                "category": PatternCategory.CREATIONAL,
                "keywords": ["step", "complex", "construction", "build", "assemble", "configuration", "fluent"],
                "indicators": ["complex object", "step by step", "different representations", "construction process"],
                "explanation": "Separates the construction of a complex object from its representation, allowing the same construction process.",
                "example": """class Builder:
    def __init__(self):
        self.reset()
    
    def reset(self):
        self._product = Product()
    
    @property
    def product(self):
        product = self._product
        self.reset()
        return product"""
            },
            
            # Structural Patterns
            "Adapter": {
                "category": PatternCategory.STRUCTURAL,
                "keywords": ["adapter", "convert", "compatible", "interface", "wrapper", "bridge", "translate"],
                "indicators": ["incompatible interfaces", "convert interface", "legacy code", "third-party library"],
                "explanation": "Allows objects with incompatible interfaces to work together by wrapping an object with a new interface.",
                "example": """class Adapter:
    def __init__(self, adaptee):
        self._adaptee = adaptee
    
    def request(self):
        return self._adaptee.specific_request()"""
            },
            "Decorator": {
                "category": PatternCategory.STRUCTURAL,
                "keywords": ["add", "enhance", "extend", "wrap", "dynamic", "runtime", "additional"],
                "indicators": ["add functionality", "dynamic behavior", "wrap objects", "extend without inheritance"],
                "explanation": "Allows adding new functionality to an object dynamically without altering its structure.",
                "example": """class Decorator:
    def __init__(self, component):
        self._component = component
    
    def operation(self):
        return f"Decorator({self._component.operation()})\""""
            },
            "Facade": {
                "category": PatternCategory.STRUCTURAL,
                "keywords": ["simplify", "interface", "subsystem", "complex", "unified", "easy", "hide"],
                "indicators": ["complex subsystem", "simplified interface", "hide complexity", "unified access"],
                "explanation": "Provides a simplified interface to a complex subsystem of classes.",
                "example": """class Facade:
    def __init__(self):
        self._subsystem1 = Subsystem1()
        self._subsystem2 = Subsystem2()
    
    def operation(self):
        self._subsystem1.operation1()
        self._subsystem2.operation2()"""
            },
            
            # Behavioral Patterns
            "Observer": {
                "category": PatternCategory.BEHAVIORAL,
                "keywords": ["notify", "subscribe", "event", "listener", "publish", "change", "update"],
                "indicators": ["one-to-many", "state changes", "notification system", "event handling"],
                "explanation": "Defines a one-to-many dependency between objects so that when one object changes state, all dependents are notified.",
                "example": """class Subject:
    def __init__(self):
        self._observers = []
    
    def attach(self, observer):
        self._observers.append(observer)
    
    def notify(self):
        for observer in self._observers:
            observer.update()"""
            },
            "Strategy": {
                "category": PatternCategory.BEHAVIORAL,
                "keywords": ["algorithm", "strategy", "switch", "choose", "select", "interchangeable", "policy"],
                "indicators": ["multiple algorithms", "switch behavior", "interchangeable strategies", "algorithm selection"],
                "explanation": "Defines a family of algorithms, encapsulates each one, and makes them interchangeable.",
                "example": """class Context:
    def __init__(self, strategy):
        self._strategy = strategy
    
    def set_strategy(self, strategy):
        self._strategy = strategy
    
    def execute_strategy(self):
        return self._strategy.execute()"""
            },
            "Command": {
                "category": PatternCategory.BEHAVIORAL,
                "keywords": ["command", "action", "execute", "undo", "redo", "queue", "request"],
                "indicators": ["encapsulate requests", "undo/redo", "queue operations", "parameterize objects"],
                "explanation": "Encapsulates a request as an object, thereby letting you parameterize clients with different requests.",
                "example": """class Command:
    def __init__(self, receiver):
        self._receiver = receiver
    
    def execute(self):
        self._receiver.action()
    
    def undo(self):
        self._receiver.undo_action()"""
            }
        }
    
    def analyze(self, problem_statement: str) -> List[PatternRecommendation]:
        """
        Analyze problem statement and return pattern recommendations
        """
        # Preprocess the text
        processed_text = self._preprocess_text(problem_statement)
        
        # Score each pattern
        scored_patterns = []
        for pattern_name, pattern_data in self.patterns.items():
            score = self._calculate_score(processed_text, pattern_data)
            if score > 0:
                scored_patterns.append((pattern_name, score, pattern_data))
        
        # Sort by score (descending)
        scored_patterns.sort(key=lambda x: x[1], reverse=True)
        
        # Create recommendations (top 3)
        recommendations = []
        for pattern_name, score, pattern_data in scored_patterns[:3]:
            recommendation = PatternRecommendation(
                pattern_name=pattern_name,
                category=pattern_data["category"],
                explanation=pattern_data["explanation"],
                example_code=pattern_data["example"],
                confidence_score=min(score, 1.0),  # Cap at 1.0
                key_indicators=pattern_data["indicators"]
            )
            recommendations.append(recommendation)
        
        return recommendations
    
    def _preprocess_text(self, text: str) -> str:
        """Preprocess the input text for analysis"""
        # Convert to lowercase
        text = text.lower()
        # Remove special characters but keep spaces
        text = re.sub(r'[^a-z0-9\s]', ' ', text)
        # Remove extra spaces
        text = re.sub(r'\s+', ' ', text).strip()
        return text
    
    def _calculate_score(self, text: str, pattern_data: dict) -> float:
        """Calculate confidence score for a pattern based on text analysis"""
        score = 0.0
        text_words = set(text.split())
        
        # Keyword matching (40% weight)
        keyword_matches = len(set(pattern_data["keywords"]) & text_words)
        keyword_score = keyword_matches / len(pattern_data["keywords"]) if pattern_data["keywords"] else 0
        score += keyword_score * 0.4
        
        # Indicator phrase matching (60% weight)
        indicator_matches = 0
        for indicator in pattern_data["indicators"]:
            if indicator.lower() in text:
                indicator_matches += 1
        indicator_score = indicator_matches / len(pattern_data["indicators"]) if pattern_data["indicators"] else 0
        score += indicator_score * 0.6
        
        return score
    
    def get_all_patterns(self) -> List[dict]:
        """Get all available patterns with their basic info"""
        patterns_list = []
        for pattern_name, pattern_data in self.patterns.items():
            patterns_list.append({
                "name": pattern_name,
                "category": pattern_data["category"].value,
                "explanation": pattern_data["explanation"]
            })
        return patterns_list
