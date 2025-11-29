# AI Story Battle Arena

A multi-agent storytelling system that demonstrates advanced AI orchestration, memory management, custom tools, observability, and evaluation. This project showcases how multiple specialized AI agents collaborate to create, twist, critique, and refine stories.

## 🎯 Project Overview

The **AI Story Battle Arena** is a capstone project that implements a complete multi-agent system with four specialized agents:

- **Writer Agent**: Generates initial stories based on user parameters
- **Plot-Twist Agent**: Injects unexpected twists into narratives
- **Critic Agent**: Evaluates stories with structured scoring
- **Refinement Agent**: Improves stories based on critic feedback

### Key Features

- ✅ Multi-agent orchestration with sequential pipeline
- ✅ Persistent memory using JSON storage
- ✅ Custom tool: Random word generator for inspiration
- ✅ Observability: Per-stage JSON logging
- ✅ Evaluation traces: CSV scores tracking
- ✅ Safety filters: Content moderation
- ✅ Mock mode: Test without API keys
- ✅ Console and web UI interfaces
- ✅ Docker deployment ready

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- OpenAI API key (optional for mock mode)
- `pip` package manager

### Step-by-Step Setup

1. **Clone or download this repository**

   ```bash
   git clone <your-repo-url>
   cd story-battle-arena
   ```

2. **Create a virtual environment**

   **macOS/Linux:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

   **Windows:**
   ```powershell
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Set OpenAI API key (optional)**

   **macOS/Linux:**
   ```bash
   export OPENAI_API_KEY='your-api-key-here'
   ```

   **Windows (PowerShell):**
   ```powershell
   $env:OPENAI_API_KEY='your-api-key-here'
   ```

   **Windows (CMD):**
   ```cmd
   set OPENAI_API_KEY=your-api-key-here
   ```

   > ⚠️ **Never commit your API key!** Use environment variables or GitHub Secrets.

5. **Run the console demo**

   ```bash
   python story_battle_arena_openai.py
   ```

   The script will prompt you for:
   - Story name/title
   - Genre
   - Characters
   - Theme
   - Tone
   - Length
   - Whether to add random words
   - Whether to use mock mode

## 🎭 Mock Mode

Mock mode allows you to test the system without an OpenAI API key. It returns deterministic mock responses for each agent, enabling you to:

- Test the orchestration pipeline
- Verify logging and memory functionality
- Develop and debug without API costs
- Run CI/CD tests safely

**To use mock mode:**
- Don't set `OPENAI_API_KEY` (automatic mock mode)
- Or explicitly choose mock mode when prompted
- Or use `--mock` flag if implemented

Mock responses are deterministic and designed to demonstrate the full pipeline flow.

## 🌐 Web UI (Flask)

A simple web interface is available via `app.py`:

```bash
python app.py
```

Then open your browser to `http://localhost:5000`

The web UI provides:
- Form-based input for story parameters
- Real-time pipeline execution
- JSON response with all agent outputs
- Optional mock mode toggle

## 🐳 Docker Deployment

### Build the Docker image

```bash
docker build -t story-battle-arena .
```

### Run the container

```bash
docker run -p 8080:8080 -e OPENAI_API_KEY=your-key-here story-battle-arena
```

### Deploy to Google Cloud Run

1. Build and push to Google Container Registry:
   ```bash
   gcloud builds submit --tag gcr.io/PROJECT-ID/story-battle-arena
   ```

2. Deploy to Cloud Run:
   ```bash
   gcloud run deploy story-battle-arena \
     --image gcr.io/PROJECT-ID/story-battle-arena \
     --platform managed \
     --region us-central1 \
     --allow-unauthenticated \
     --set-env-vars OPENAI_API_KEY=your-key-here
   ```

   > ⚠️ **Security Note**: For production, use Cloud Run secrets management instead of `--set-env-vars`.

## 📁 Project Structure

```
story-battle-arena/
├── story_battle_arena_openai.py  # Main orchestration script
├── app.py                         # Flask web UI
├── requirements.txt               # Python dependencies
├── Dockerfile                     # Docker configuration
├── README.md                      # This file
├── LICENSE                        # MIT License
├── CONTRIBUTING.md                # Contribution guidelines
├── .gitignore                     # Git ignore rules
├── scores.csv                     # Evaluation scores (generated)
├── memory.json                    # Agent memory (generated)
├── logs/                          # Stage logs (generated)
├── prompts/                       # Prompt templates
│   ├── writer.tpl
│   ├── twist.tpl
│   ├── critic.tpl
│   └── refine.tpl
└── .github/
    └── workflows/
        └── ci.yml                 # GitHub Actions CI
```

## 🔐 GitHub Secrets Setup

To use the OpenAI API in GitHub Actions or deployments:

1. **Create a GitHub repository** (if not already created):
   ```bash
   gh repo create story-battle-arena --public
   ```

2. **Add the API key as a secret**:
   ```bash
   gh secret set OPENAI_API_KEY --body "your-api-key-here"
   ```

3. **Verify the secret**:
   ```bash
   gh secret list
   ```

   > ⚠️ **Never commit API keys to the repository!** Always use GitHub Secrets or environment variables.

## 🧪 Testing & CI/CD

The project includes a GitHub Actions workflow (`.github/workflows/ci.yml`) that:

- Runs on every push
- Sets up Python environment
- Installs dependencies
- Runs smoke tests (without API calls)

To run tests locally:

```bash
# Smoke test
python -c "print('smoke test OK')"

# Run with mock mode
python story_battle_arena_openai.py
# (Choose mock mode when prompted)
```

## 📊 Output Files

The system generates several output files:

- **`scores.csv`**: Evaluation scores for each story run
- **`memory.json`**: Persistent memory of all stories
- **`logs/`**: Per-stage JSON logs with timestamps

## 🎓 Kaggle Submission Tips

For Kaggle notebook submissions:

1. **Use mock mode** for initial testing
2. **Record a 3-minute demo** showing:
   - Console input/output
   - Agent pipeline execution
   - Scores and logs generation
   - Memory persistence
3. **Include screenshots** of:
   - Terminal output
   - Generated files (scores.csv, logs/)
   - Web UI (if used)
4. **Document**:
   - Multi-agent orchestration
   - Memory usage
   - Custom tool (random words)
   - Observability (logs)
   - Evaluation traces (scores.csv)

## 🛡️ Safety & Security

### Content Safety

The system includes a safety filter that checks user inputs for banned topics:
- Explicit instructions to commit wrongdoing
- Illegal actions
- Sexual content
- Violence against children
- Terrorism
- Hate speech

If banned content is detected, the system politely refuses and logs the refusal.

### API Key Security

- ✅ Never commit API keys to the repository
- ✅ Use environment variables (`OPENAI_API_KEY`)
- ✅ Use GitHub Secrets for CI/CD
- ✅ Use Cloud Run secrets for production deployments
- ✅ `.gitignore` excludes `.env` files

## 📝 License

This project is licensed under the MIT License. See `LICENSE` for details.

## 🤝 Contributing

See `CONTRIBUTING.md` for contribution guidelines.

## 📧 Support

For issues, questions, or contributions, please open an issue on GitHub.

---

**Built with ❤️ for the AI Story Battle Arena capstone project**

