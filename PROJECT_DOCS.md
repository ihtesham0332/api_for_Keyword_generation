# 📘 SEO Keyword Analyzer API - Project Documentation

## 1. Project Overview
This project is a high-performance **Microservice** built with **FastAPI**. Its purpose is to act as an intelligent SEO (Search Engine Optimization) consultant. It accepts raw text (like a video topic or blog idea) and uses Google's **Gemini Generative AI** to output a structured strategy containing keywords, viral hashtags, and target audience analysis.

---

## 2. Directory Structure & File Explanation

```
SEO_Analyzer_FastAPI/
├── main.py                 # 🚀 The Entry Point
├── requirements.txt        # 📦 Dependencies
├── models/
│   └── schemas.py          # 🏗️ Data Structure (Validation)
└── services/
    └── analyzer.py         # 🧠 The Brain (AI Logic)
```

### A. `main.py` (The Traffic Controller)
This is where the application starts.
- **FastAPI App**: Initializes the web server.
- **Endpoint `/analyze-seo`**: A specific "door" where users send data.
- **Logic**: When a request comes in, it checks the data format and passes it to the *Brain* (`analyzer.py`).

### B. `models/schemas.py` (The Blueprint)
This file defines exactly what data looks like using **Pydantic**.
- `SEORequest`: Ensures the user sends a JSON with a `"content"` field (String).
- `SEOResponse`: Ensures the API returns a standard format (Keywords, Hashtags, Tips) so the frontend never crashes.

### C. `services/analyzer.py` (The Brain)
This contains the core business logic.
- **Loading Environment**: Finds your `.env` file to get the Secret Key.
- **Prompt Engineering**: Constructs a strict prompt telling the AI to act as an "SEO Strategist".
- **AI Call**: Sends the prompt to Google Gemini.
- **JSON Parsing**: Takes the AI's raw text response and converts it into a clean Python Dictionary.

---

## 3. How the Logic Works (A to Z)

1.  **Request**: You send `POST /analyze-seo` with `{"content": "youtube automation"}`.
2.  **Validation**: `main.py` uses `schemas.py` to confirm you sent text, not a number or empty file.
3.  **Processing**:
    - The code calls `analyze_seo_content("youtube automation")`.
    - It builds a prompt: *"Analyze 'youtube automation' and give me high-volume keywords..."*
4.  **AI Interaction**:
    - The system tries to connect to `gemini-2.0-flash`.
    - If that model is busy or broken (404), it automatically loops to the next backup model (`gemini-flash-latest`).
    - This "Fallback Loop" ensures high reliability.
5.  **Response Handling**:
    - The AI returns a JSON-formatted string.
    - Python parses this string.
    - The function returns the data.
6.  **Response**: You receive the JSON data with code `200 OK`.

---

## 4. How to Use & Run (Step-by-Step)

### Step 1: Install Requirements
Open your terminal in the project folder and run:
```bash
pip install -r requirements.txt
```

### Step 2: Run the Server
Start the API server (Uvicorn):
```bash
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```
- `host 0.0.0.0`: Allows it to work on LAN (WiFi).
- `reload`: Updates automatically when you save code.

### Step 3: Test with Swagger UI
1.  Open your browser to: **[http://localhost:8000/docs](http://localhost:8000/docs)**
2.  Click **POST /analyze-seo**.
3.  Click **Try it out**.
4.  Enter your topic in the "content" field.
5.  Click **Execute**.
6.  See the results below!

---

## 5. Troubleshooting
- **Error 500 "GEMINI_API_KEY not found"**: correct: Ensure your `.env` file is in the parent directory or properly loaded in `analyzer.py`.
- **404 Model Not Found**: The code handles this by trying multiple models, but ensure `MODELS_FALLBACK` contains valid model names correctly.
