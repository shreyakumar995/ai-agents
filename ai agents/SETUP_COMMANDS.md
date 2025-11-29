# Quick Setup Commands Reference

## Virtual Environment Setup

### macOS/Linux
```bash
python3 -m venv venv
source venv/bin/activate
```

### Windows (PowerShell)
```powershell
python -m venv venv
venv\Scripts\activate
```

### Windows (CMD)
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Set OpenAI API Key

### macOS/Linux
```bash
export OPENAI_API_KEY='your-api-key-here'
```

### Windows (PowerShell)
```powershell
$env:OPENAI_API_KEY='your-api-key-here'
```

### Windows (CMD)
```cmd
set OPENAI_API_KEY=your-api-key-here
```

### Permanent (macOS/Linux - add to ~/.bashrc or ~/.zshrc)
```bash
echo 'export OPENAI_API_KEY="your-api-key-here"' >> ~/.bashrc
source ~/.bashrc
```

## Run Console Demo

```bash
python story_battle_arena_openai.py
```

## Run Flask Web UI

```bash
python app.py
```

Then open: http://localhost:8080 (or http://localhost:5000 if PORT not set)

## Git & GitHub Setup

### Initialize Git Repository
```bash
git init
git add .
git commit -m "Initial commit: AI Story Battle Arena"
```

### Create GitHub Repository (using GitHub CLI)
```bash
# Install gh CLI if not installed:
# macOS: brew install gh
# Linux: See https://cli.github.com/manual/installation

# Authenticate (first time only)
gh auth login

# Create repository
gh repo create story-battle-arena --public --source=. --remote=origin

# Push code
git push -u origin main
```

### Add GitHub Secret (API Key)
```bash
gh secret set OPENAI_API_KEY --body "your-api-key-here"
```

### Verify Secret
```bash
gh secret list
```

## Docker Commands

### Build Image
```bash
docker build -t story-battle-arena .
```

### Run Container
```bash
docker run -p 8080:8080 -e OPENAI_API_KEY=your-key-here story-battle-arena
```

### Run in Background
```bash
docker run -d -p 8080:8080 -e OPENAI_API_KEY=your-key-here --name story-arena story-battle-arena
```

## Testing Commands

### Smoke Test
```bash
python -c "print('smoke test OK')"
```

### Import Test
```bash
python -c "from story_battle_arena_openai import WriterAgent, TwistAgent, CriticAgent, RefineAgent; print('Import test OK')"
```

### Run with Mock Mode (no API key needed)
```bash
python story_battle_arena_openai.py
# Choose 'y' when prompted for mock mode
```

