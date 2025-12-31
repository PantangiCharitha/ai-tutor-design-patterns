from fastapi import APIRouter, HTTPException
from app.models.pattern import AnalysisRequest, AnalysisResponse
from app.services.pattern_analyzer import PatternAnalyzer
import time

router = APIRouter()

@router.post("/analyze", response_model=AnalysisResponse)
async def analyze_problem_statement(request: AnalysisRequest):
    """
    Analyze a problem statement and recommend design patterns.
    
    - **problem_statement**: The software problem description to analyze
    """
    try:
        # Start timing the analysis
        start_time = time.time()
        
        # Initialize the pattern analyzer
        analyzer = PatternAnalyzer()
        
        # Analyze the problem statement
        recommendations = analyzer.analyze(request.problem_statement)
        
        # Calculate analysis time
        analysis_time = time.time() - start_time
        
        # Return the response
        return AnalysisResponse(
            success=True,
            recommendations=recommendations,
            processed_text=request.problem_statement,
            analysis_time=analysis_time
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")

@router.get("/patterns")
async def get_available_patterns():
    """
    Get list of all available design patterns with their categories.
    """
    try:
        analyzer = PatternAnalyzer()
        patterns = analyzer.get_all_patterns()
        return {"patterns": patterns}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to retrieve patterns: {str(e)}")
