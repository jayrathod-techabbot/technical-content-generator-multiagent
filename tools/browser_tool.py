import os
from crewai_tools import TavilySearchTool

# 'advanced' depth includes AI-driven re-ranking and better quality scores
tavily_tool = TavilySearchTool(
    search_depth="advanced", 
    max_results=5,
    include_answer=True
)