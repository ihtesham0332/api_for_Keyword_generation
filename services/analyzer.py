import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

from pathlib import Path

# Load .env from parent directory
env_path = Path(__file__).resolve().parent.parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

API_KEY = os.getenv("GEMINI_API_KEY")

if API_KEY:
    genai.configure(api_key=API_KEY)

MODELS_FALLBACK = [
    'gemini-2.0-flash',
    'gemini-flash-latest',
    'gemini-pro-latest'
]

def handle_api_error(e, model_name):
    print(f"❌ Error with {model_name}: {e}")

def analyze_seo_content(content: str) -> dict:
    """
    Analyzes content to generate SEO keywords, hashtags, and strategy.
    Returns a dictionary matching the SEOResponse schema.
    """
    if not API_KEY:
        return {"error": f"GEMINI_API_KEY not found. Looked in: {env_path}, File exists: {env_path.exists()}"}

    prompt = f"""
    You are a World-Class SEO Strategist & Data Scientist.
    Analyze the following content/topic and generate a professional Keyword Strategy Report.
    
    Topic/Content: "{content[:2000]}"
    
    Output strictly valid JSON with this structure:
    {{
        "core_keywords": [
            {{"keyword": "example 1", "search_volume": "High", "competition": "Medium", "relevance": 95}},
            {{"keyword": "example 2", "search_volume": "Very High", "competition": "High", "relevance": 90}}
        ],
        "related_phrases": [
            "phrase 1", "phrase 2", "phrase 3", "phrase 4", "phrase 5"
        ],
        "viral_hashtags": [
            {{"tag": "#Example", "post_count": "1M+"}},
            {{"tag": "#NicheTag", "post_count": "50K+"}}
        ],
        "strategy_tips": [
            "Tip 1...", "Tip 2..."
        ],
        "target_audience": "Describe the ideal audience for this content."
    }}

    CRITICAL:
    - METRICS: Estimate 'search_volume' (Low/Medium/High/Very High) and 'competition' based on industry knowledge.
    - RELEVANCE: 0-100 score.
    - Do NOT use markdown code blocks. Output RAW JSON only.
    """

    last_error = "No models attempted"
    for model_name in MODELS_FALLBACK:
        try:
            model = genai.GenerativeModel(model_name)
            response = model.generate_content(prompt)
            
            if response and response.text:
                text = response.text.replace("```json", "").replace("```", "").strip()
                try:
                    data = json.loads(text)
                    return data
                except json.JSONDecodeError:
                    last_error = "JSON Decode Error"
                    continue # Try next model if JSON is broken
        except Exception as e:
            handle_api_error(e, model_name)
            last_error = str(e)
            continue
            
    return {"error": f"Analysis failed. Last error: {last_error}"}
