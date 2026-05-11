# AI Social Proof Writer 🌟

An intelligent testimonial generation system that analyzes customer reviews, detects emotions, and generates compelling social proof content with product images.

## Features

✨ **Emotion Detection** - Analyzes customer reviews to identify emotional sentiment
🎯 **Smart Testimonial Generation** - Creates persuasive testimonial copy based on review content
📸 **Image Support** - Handles product images for enhanced testimonials
⚡ **FastAPI Backend** - High-performance REST API for testimonial generation
🎨 **Streamlit UI** - User-friendly web interface for easy interaction
🤖 **Qwen LLM** - Fine-tuned language model for accurate content generation

## Project Structure

```
ai-social-proof/
├── qwen_finetuned/             # Fine-tuned Qwen model
│   ├── Modelfile
│   └── qwen-finetuned-q4_k_m.gguf
├── uploads/                    # Uploaded images storage
├── app.py                      # Main Streamlit UI application
├── main.py                     # Main FastAPI backend API endpoints
├── emotion_chain.py            # Emotion detection chain
├── testimonial_chain.py        # Testimonial generation chain
├── testimonial_service.py      # Testimonial generation service
├── llm_loader.py               # Qwen model loader
├── emotion_detect_prompt.txt   # Prompt for emotion classification
├── testimonial_prompt.txt     # Prompt for testimonial generation
├── social_proof_emotion.json   # Emotion dataset / reference data
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## Prerequisites

- Python 3.10+
- Ollama (for running local LLMs)
- Windows/Mac/Linux

## Installation

### 1. Clone/Setup Project

```bash
cd c:\Users\Moorthy\Downloads\ai-social-proof
```

### 2. Create Virtual Environment (if not already created)

```bash
python -m venv env1234
```

### 3. Activate Virtual Environment

**Windows (PowerShell):**

```powershell
.\env1234\Scripts\Activate.ps1
```

**Windows (Command Prompt):**

```cmd
env1234\Scripts\activate.bat
```

**Mac/Linux:**

```bash
source env1234/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Setup Ollama (Required for LLM)

Install Ollama from: https://ollama.ai

After installation, load the Qwen model:

```bash
ollama pull qwen
```

Or use the fine-tuned model if available:

```bash
ollama run qwen-finetuned
```

## Configuration

Update [llm_loader.py](llm_loader.py) if needed to match your setup.

## Running the Application

### Option 1: Run Both Backend & Frontend (Recommended)

**Terminal 1 - Start FastAPI Backend:**

```bash
cd c:\Users\Moorthy\Downloads\ai-social-proof
.\env1234\Scripts\Activate.ps1
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Terminal 2 - Start Streamlit UI:**

```bash
cd c:\Users\Moorthy\Downloads\ai-social-proof
.\env1234\Scripts\Activate.ps1
streamlit run app.py
```

The UI will open at: `http://localhost:8501`

### Option 2: API-Only (Direct Backend Testing)

```bash
cd c:\Users\Moorthy\Downloads\ai-social-proof
.\env1234\Scripts\Activate.ps1
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

API will be available at: `http://localhost:8000`

- Interactive docs: `http://localhost:8000/docs`
- Alternative docs: `http://localhost:8000/redoc`

## Usage

### Via Streamlit UI (Easiest)

1. Navigate to `http://localhost:8501`
2. Enter:
   - Brand Name (e.g., "Nike")
   - Product Name (e.g., "Air Max 90")
   - Customer Review (detailed feedback)
   - Product Image (PNG/JPG)
3. Click "✨ Generate Testimonial"
4. View generated testimonial with detected emotion

### Via API (Direct)

**Generate Testimonial:**

```bash
curl -X POST "http://localhost:8000/generate" \
  -F "brand=Nike" \
  -F "product=Air Max 90" \
  -F "review=This product changed my workout experience completely!" \
  -F "image=@path/to/image.jpg"
```

**Response:**

```json
{
  "brand": "Nike",
  "product": "Air Max 90",
  "emotion": "Joy",
  "image": "image.jpg",
  "testimonial": "Generated testimonial text..."
}
```

## System Workflow

```
Customer Review Input
       ↓
Emotion Detection Chain (Detects: Joy, Trust, Excitement, etc.)
       ↓
Testimonial Generation Chain (Uses emotion context)
       ↓
Output with Image & Metadata
```

### Emotion Categories

- Joy
- Trust
- Excitement
- Frustration
- Confusion
- Disappointment
- Surprise
- Neutral

## Dependencies

| Package               | Purpose                  |
| --------------------- | ------------------------ |
| `langchain`           | AI chain orchestration   |
| `langchain-core`      | Core LangChain utilities |
| `langchain-community` | Community integrations   |
| `langchain-ollama`    | Ollama LLM integration   |
| `fastapi`             | REST API framework       |
| `uvicorn`             | ASGI server              |
| `streamlit`           | Web UI framework         |
| `pydantic`            | Data validation          |

## Troubleshooting

### Issue: "Connection refused" when connecting to Ollama

**Solution:** Make sure Ollama is running

```bash
ollama serve
```

### Issue: Streamlit can't connect to API

**Solution:** Verify FastAPI is running on port 8000

```bash
# Check if port 8000 is in use
netstat -ano | findstr :8000
```

### Issue: Virtual environment not activating

**Solution:** Try PowerShell execution policy

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## Development

To modify prompts or add features:

1. **Edit Prompts:** Update `emotion_detect_prompt.txt` or `testimonial_prompt.txt`
2. **Modify Chains:** Edit `emotion_chain.py` or `testimonial_chain.py`
3. **Extend API:** Add endpoints in `main.py`
4. **Update UI:** Modify `app.py`

## File Uploads

Generated images are stored in the `uploads/` directory. Clear this folder periodically to manage disk space.

## Performance Tips

- Use GPU-accelerated Ollama if available
- Optimize Qwen model quantization for speed vs accuracy
- Enable caching for repeated reviews
- Monitor API response times

## License

MIT License

## Support

For issues or questions, check the code documentation or review the chain implementations in the root files.
