# ADK Math Tutor — Programmatic Execution

## Quick start (VSCode)

### 1. Create and activate a virtual environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac / Linux
source venv/bin/activate
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set your Gemini API key

**Option A — terminal (recommended)**
```bash
# Windows (PowerShell)
$env:GOOGLE_API_KEY = "your-api-key-here"
$env:GOOGLE_GENAI_USE_VERTEXAI = "FALSE"

# Mac / Linux
export GOOGLE_API_KEY="your-api-key-here"
export GOOGLE_GENAI_USE_VERTEXAI="FALSE"
```

**Option B — hardcode in agent.py**

Uncomment these two lines near the top of `agent.py`:
```python
os.environ["GOOGLE_API_KEY"]            = "your-api-key-here"
os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "FALSE"
```

Get a free API key at: https://aistudio.google.com/app/apikey

### 4. Run
```bash
python agent.py
```

## What it does
- Runs a demo with 3 preset questions (Socratic math tutoring)
- Then enters an interactive REPL — type any math question
- Type `exit` to quit

## File structure
```
adk_math_tutor/
├── agent.py          ← main entry point
├── requirements.txt  ← dependencies
└── README.md
```
