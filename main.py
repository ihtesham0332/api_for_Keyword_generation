from fastapi import FastAPI, HTTPException
from models.schemas import SEORequest, SEOResponse
from services.analyzer import analyze_seo_content
import uvicorn
import os

app = FastAPI(
    title="SEO Keyword Analyzer API",
    description="Professional SEO Analysis using Generative AI",
    version="1.0.0"
)

@app.get("/")
def read_root():
    return {"status": "active", "service": "SEO Analyzer API"}

@app.post("/analyze-seo", response_model=SEOResponse)
def analyze_seo(request: SEORequest):
    """
    Analyzes the provided content and returns a detailed SEO strategy.
    """
    result = analyze_seo_content(request.content)
    
    if "error" in result and result["error"]:
        raise HTTPException(status_code=500, detail=result["error"])
        
    return result

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
