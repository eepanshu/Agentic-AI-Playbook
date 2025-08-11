"""
Utility functions for the agentic AI agents.
"""

import os
import re
from typing import Dict, Any, Optional
import openai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure OpenAI
openai.api_key = os.getenv("OPENAI_API_KEY")

def llm_call(prompt: str, model: str = None, temperature: float = None) -> str:
    """
    Make a call to the LLM (OpenAI GPT by default).
    
    Args:
        prompt: The input prompt for the LLM
        model: The model to use (defaults to environment variable)
        temperature: The temperature for generation
        
    Returns:
        The generated response from the LLM
    """
    if not openai.api_key:
        raise ValueError("OpenAI API key not found. Please set OPENAI_API_KEY in your .env file")
    
    model = model or os.getenv("DEFAULT_MODEL", "gpt-4")
    temperature = temperature or float(os.getenv("TEMPERATURE", "0.7"))
    max_tokens = int(os.getenv("MAX_TOKENS", "1000"))
    
    try:
        response = openai.ChatCompletion.create(
            model=model,
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=temperature,
            max_tokens=max_tokens
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error calling LLM: {str(e)}"

def extract_xml(text: str, tag: str) -> str:
    """
    Extract content from XML-like tags in text.
    
    Args:
        text: The text containing XML-like tags
        tag: The tag name to extract (without < >)
        
    Returns:
        The content inside the specified tags, or empty string if not found
    """
    pattern = f"<{tag}>(.*?)</{tag}>"
    match = re.search(pattern, text, re.DOTALL)
    if match:
        return match.group(1).strip()
    return ""

def format_currency(amount: float) -> str:
    """Format a number as currency."""
    return f"${amount:,.2f}"

def validate_budget(budget: Any) -> float:
    """Validate and convert budget to float."""
    try:
        return float(budget)
    except (ValueError, TypeError):
        raise ValueError(f"Invalid budget value: {budget}")

def parse_user_preferences(preferences: Dict[str, Any]) -> Dict[str, Any]:
    """Parse and validate user preferences."""
    default_preferences = {
        "colors": ["navy", "black", "gray", "white"],
        "fit": "regular",
        "style": "casual",
        "size": "M",
        "price_range": {"min": 0, "max": 1000}
    }
    
    # Merge with defaults
    parsed = {**default_preferences, **preferences}
    
    # Validate specific fields
    if "colors" in parsed and not isinstance(parsed["colors"], list):
        parsed["colors"] = [parsed["colors"]]
    
    return parsed

def log_agent_interaction(interaction_type: str, data: Dict[str, Any], user_id: str = "anonymous"):
    """Log agent interactions for analysis."""
    timestamp = __import__('datetime').datetime.now().isoformat()
    log_entry = {
        "timestamp": timestamp,
        "user_id": user_id,
        "interaction_type": interaction_type,
        "data": data
    }
    
    # In a real implementation, you'd save this to a database or logging service
    print(f"[LOG] {log_entry}")

def calculate_similarity(text1: str, text2: str) -> float:
    """Calculate simple text similarity (placeholder for more sophisticated methods)."""
    words1 = set(text1.lower().split())
    words2 = set(text2.lower().split())
    
    if not words1 or not words2:
        return 0.0
    
    intersection = words1.intersection(words2)
    union = words1.union(words2)
    
    return len(intersection) / len(union) if union else 0.0

def safe_divide(numerator: float, denominator: float, default: float = 0.0) -> float:
    """Safely divide two numbers, returning default if denominator is zero."""
    try:
        return numerator / denominator if denominator != 0 else default
    except (TypeError, ValueError):
        return default

class AgentError(Exception):
    """Custom exception for agent-related errors."""
    pass

class ConfigurationError(AgentError):
    """Exception raised for configuration-related errors."""
    pass

class ToolError(AgentError):
    """Exception raised for tool-related errors."""
    pass
