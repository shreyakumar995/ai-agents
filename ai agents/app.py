#!/usr/bin/env python3
"""
Flask Web UI for AI Story Battle Arena
Dark neon gaming-style single-file web interface for the multi-agent storytelling system.
"""

import os
import json
from flask import Flask, request, jsonify, render_template_string
from story_battle_arena_openai import (
    WriterAgent, TwistAgent, CriticAgent, RefineAgent,
    get_random_words, safety_filter, save_log, save_memory, load_memory
)

app = Flask(__name__)

# HTML template for the web UI with dark neon gaming-style design
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI Story Battle Arena</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Rajdhani', sans-serif;
            background: linear-gradient(135deg, #0C0F1A 0%, #1C1F33 100%);
            color: #E0E0E0;
            min-height: 100vh;
            padding: 1rem;
            position: relative;
            overflow-x: hidden;
        }
        
        /* Floating shards/particles effect */
        body::before {
            content: '';
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background-image: 
                radial-gradient(2px 2px at 20% 30%, rgba(0, 246, 255, 0.3), transparent),
                radial-gradient(2px 2px at 60% 70%, rgba(181, 124, 255, 0.3), transparent),
                radial-gradient(1px 1px at 50% 50%, rgba(0, 246, 255, 0.2), transparent),
                radial-gradient(1px 1px at 80% 10%, rgba(181, 124, 255, 0.2), transparent),
                radial-gradient(2px 2px at 40% 80%, rgba(0, 246, 255, 0.25), transparent);
            background-size: 200% 200%;
            animation: float 20s ease-in-out infinite;
            pointer-events: none;
            z-index: 0;
        }
        
        @keyframes float {
            0%, 100% { background-position: 0% 0%; }
            50% { background-position: 100% 100%; }
        }
        
        .container {
            max-width: 1400px;
            margin: 0 auto;
            padding: 2rem;
            position: relative;
            z-index: 1;
        }
        
        .header {
            text-align: center;
            margin-bottom: 3rem;
            padding: 2rem 0;
        }
        
        h1 {
            font-family: 'Orbitron', sans-serif;
            font-size: clamp(2.5rem, 6vw, 4.5rem);
            font-weight: 900;
            color: #00F6FF;
            text-transform: uppercase;
            letter-spacing: 0.1em;
            margin-bottom: 0.5rem;
            text-shadow: 
                0 0 10px #00F6FF,
                0 0 20px #00F6FF,
                0 0 30px #00F6FF,
                0 0 40px #00F6FF;
            animation: glow-pulse 2s ease-in-out infinite alternate;
        }
        
        @keyframes glow-pulse {
            from {
                text-shadow: 
                    0 0 10px #00F6FF,
                    0 0 20px #00F6FF,
                    0 0 30px #00F6FF,
                    0 0 40px #00F6FF;
            }
            to {
                text-shadow: 
                    0 0 20px #00F6FF,
                    0 0 30px #00F6FF,
                    0 0 40px #00F6FF,
                    0 0 50px #00F6FF,
                    0 0 60px #00F6FF;
            }
        }
        
        .subtitle {
            font-size: 1.2rem;
            color: #B57CFF;
            font-weight: 300;
            letter-spacing: 0.2em;
            text-transform: uppercase;
        }
        
        .form-card {
            background: rgba(20, 23, 40, 0.8);
            border: 2px solid #00F6FF;
            border-radius: 16px;
            padding: 2rem;
            margin-bottom: 2rem;
            box-shadow: 
                0 0 20px rgba(0, 246, 255, 0.3),
                inset 0 0 20px rgba(0, 246, 255, 0.1);
            transition: all 0.3s ease;
        }
        
        .form-card:hover {
            border-color: #B57CFF;
            box-shadow: 
                0 0 30px rgba(181, 124, 255, 0.5),
                inset 0 0 30px rgba(181, 124, 255, 0.2);
        }
        
        .form-grid {
            display: flex;
            flex-wrap: wrap;
            gap: 1.5rem;
            margin-bottom: 1.5rem;
        }
        
        .form-group {
            flex: 1 1 280px;
            display: flex;
            flex-direction: column;
            gap: 0.5rem;
        }
        
        label {
            font-size: 1rem;
            font-weight: 600;
            color: #00F6FF;
            text-transform: uppercase;
            letter-spacing: 0.1em;
        }
        
        input, select, textarea {
            width: 100%;
            padding: 0.75rem 1rem;
            background: rgba(12, 15, 26, 0.8);
            border: 1px solid #00F6FF;
            border-radius: 8px;
            color: #E0E0E0;
            font-family: 'Rajdhani', sans-serif;
            font-size: 1rem;
            transition: all 0.3s ease;
        }
        
        input:focus, select:focus, textarea:focus {
            outline: none;
            border-color: #B57CFF;
            box-shadow: 
                0 0 10px rgba(181, 124, 255, 0.5),
                inset 0 0 10px rgba(181, 124, 255, 0.1);
            background: rgba(12, 15, 26, 0.95);
        }
        
        textarea {
            resize: vertical;
            min-height: 100px;
        }
        
        .checkbox-group {
            display: flex;
            align-items: center;
            gap: 0.75rem;
            padding: 1rem;
            background: rgba(12, 15, 26, 0.6);
            border: 1px solid #00F6FF;
            border-radius: 8px;
            margin-bottom: 1rem;
            transition: all 0.3s ease;
        }
        
        .checkbox-group:hover {
            border-color: #B57CFF;
            box-shadow: 0 0 10px rgba(181, 124, 255, 0.3);
        }
        
        .checkbox-group input[type="checkbox"] {
            width: 20px;
            height: 20px;
            accent-color: #00F6FF;
            cursor: pointer;
        }
        
        .checkbox-group label {
            font-size: 1rem;
            font-weight: 400;
            color: #E0E0E0;
            text-transform: none;
            letter-spacing: 0;
            cursor: pointer;
            flex: 1;
        }
        
        .button-container {
            display: flex;
            justify-content: center;
            margin-top: 2rem;
        }
        
        button {
            position: relative;
            padding: 1rem 3rem;
            background: linear-gradient(135deg, #00F6FF 0%, #B57CFF 100%);
            border: none;
            border-radius: 8px;
            font-family: 'Orbitron', sans-serif;
            font-size: 1.2rem;
            font-weight: 700;
            color: #0C0F1A;
            text-transform: uppercase;
            letter-spacing: 0.1em;
            cursor: pointer;
            box-shadow: 
                0 0 20px rgba(0, 246, 255, 0.6),
                0 0 40px rgba(181, 124, 255, 0.4),
                inset 0 0 20px rgba(255, 255, 255, 0.2);
            transition: all 0.3s ease;
            overflow: hidden;
        }
        
        button::before {
            content: '';
            position: absolute;
            top: 0;
            left: -100%;
            width: 100%;
            height: 100%;
            background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.3), transparent);
            transition: left 0.5s ease;
        }
        
        button:hover::before {
            left: 100%;
        }
        
        button:hover {
            transform: translateY(-2px);
            box-shadow: 
                0 0 30px rgba(0, 246, 255, 0.8),
                0 0 60px rgba(181, 124, 255, 0.6),
                inset 0 0 30px rgba(255, 255, 255, 0.3);
        }
        
        button:active {
            transform: translateY(0);
        }
        
        button:disabled {
            opacity: 0.5;
            cursor: not-allowed;
            transform: none;
        }
        
        .loading {
            text-align: center;
            padding: 2rem;
            display: none;
        }
        
        .loading.show {
            display: block;
        }
        
        .loading-spinner {
            width: 60px;
            height: 60px;
            border: 4px solid rgba(0, 246, 255, 0.2);
            border-top-color: #00F6FF;
            border-right-color: #B57CFF;
            border-radius: 50%;
            animation: spin 1s linear infinite;
            margin: 0 auto 1rem;
            box-shadow: 0 0 20px rgba(0, 246, 255, 0.5);
        }
        
        @keyframes spin {
            to { transform: rotate(360deg); }
        }
        
        .loading p {
            color: #00F6FF;
            font-size: 1.2rem;
            font-weight: 500;
        }
        
        .error {
            background: rgba(186, 26, 26, 0.2);
            border: 2px solid #BA1A1A;
            color: #FF6B6B;
            padding: 1rem 1.5rem;
            border-radius: 8px;
            margin: 1.5rem 0;
            display: none;
            box-shadow: 0 0 20px rgba(186, 26, 26, 0.5);
        }
        
        .error.show {
            display: block;
            animation: slideIn 0.3s ease;
        }
        
        @keyframes slideIn {
            from {
                opacity: 0;
                transform: translateY(-10px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .result {
            display: none;
        }
        
        .result.show {
            display: block;
            animation: fadeIn 0.5s ease;
        }
        
        @keyframes fadeIn {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .result-grid {
            display: flex;
            flex-wrap: wrap;
            gap: 1.5rem;
            margin-top: 2rem;
        }
        
        .result-card {
            flex: 1 1 300px;
            background: rgba(20, 23, 40, 0.8);
            border: 2px solid #00F6FF;
            border-radius: 16px;
            padding: 1.5rem;
            box-shadow: 
                0 0 20px rgba(0, 246, 255, 0.3),
                inset 0 0 20px rgba(0, 246, 255, 0.1);
            transition: all 0.3s ease;
            position: relative;
        }
        
        .result-card::before {
            content: '';
            position: absolute;
            top: -2px;
            left: -2px;
            right: -2px;
            bottom: -2px;
            border-radius: 16px;
            background: linear-gradient(45deg, #00F6FF, #B57CFF, #00F6FF);
            opacity: 0;
            z-index: -1;
            transition: opacity 0.3s ease;
        }
        
        .result-card:hover {
            transform: translateY(-5px);
            border-color: #B57CFF;
        }
        
        .result-card:hover::before {
            opacity: 0.5;
            animation: border-glow 2s ease-in-out infinite;
        }
        
        @keyframes border-glow {
            0%, 100% { opacity: 0.5; }
            50% { opacity: 0.8; }
        }
        
        .result-card h3 {
            font-family: 'Orbitron', sans-serif;
            font-size: 1.5rem;
            font-weight: 700;
            color: #00F6FF;
            margin-bottom: 1rem;
            text-transform: uppercase;
            letter-spacing: 0.1em;
            text-shadow: 0 0 10px rgba(0, 246, 255, 0.8);
        }
        
        .result-card p {
            color: #E0E0E0;
            line-height: 1.8;
            white-space: pre-wrap;
            font-size: 1rem;
        }
        
        .twist-description {
            font-style: italic;
            color: #B57CFF;
            margin-bottom: 1rem;
            padding: 0.75rem;
            background: rgba(181, 124, 255, 0.1);
            border-left: 3px solid #B57CFF;
            border-radius: 4px;
            text-shadow: 0 0 5px rgba(181, 124, 255, 0.5);
        }
        
        .scores-container {
            display: flex;
            flex-wrap: wrap;
            gap: 1rem;
            margin-bottom: 1rem;
        }
        
        .stat-badge {
            flex: 1 1 120px;
            background: linear-gradient(135deg, rgba(0, 246, 255, 0.2) 0%, rgba(181, 124, 255, 0.2) 100%);
            border: 2px solid #00F6FF;
            border-radius: 12px;
            padding: 1rem;
            text-align: center;
            position: relative;
            overflow: hidden;
            box-shadow: 
                0 0 15px rgba(0, 246, 255, 0.4),
                inset 0 0 15px rgba(0, 246, 255, 0.1);
            transition: all 0.3s ease;
        }
        
        .stat-badge::before {
            content: '';
            position: absolute;
            top: -50%;
            left: -50%;
            width: 200%;
            height: 200%;
            background: radial-gradient(circle, rgba(0, 246, 255, 0.3) 0%, transparent 70%);
            animation: pulse 2s ease-in-out infinite;
        }
        
        @keyframes pulse {
            0%, 100% { transform: scale(0.8); opacity: 0.5; }
            50% { transform: scale(1.2); opacity: 0.8; }
        }
        
        .stat-badge:hover {
            transform: scale(1.1);
            border-color: #B57CFF;
            box-shadow: 
                0 0 25px rgba(181, 124, 255, 0.6),
                inset 0 0 25px rgba(181, 124, 255, 0.2);
        }
        
        .stat-label {
            font-size: 0.75rem;
            font-weight: 600;
            color: #00F6FF;
            text-transform: uppercase;
            letter-spacing: 0.1em;
            margin-bottom: 0.5rem;
            position: relative;
            z-index: 1;
        }
        
        .stat-value {
            font-family: 'Orbitron', sans-serif;
            font-size: 2rem;
            font-weight: 700;
            color: #B57CFF;
            text-shadow: 
                0 0 10px rgba(181, 124, 255, 0.8),
                0 0 20px rgba(181, 124, 255, 0.5);
            position: relative;
            z-index: 1;
        }
        
        .commentary-section {
            margin-top: 1.5rem;
            padding-top: 1.5rem;
            border-top: 2px solid rgba(0, 246, 255, 0.3);
        }
        
        .commentary-section h4 {
            font-family: 'Orbitron', sans-serif;
            font-size: 1.2rem;
            font-weight: 700;
            color: #B57CFF;
            margin-bottom: 0.75rem;
            text-transform: uppercase;
            letter-spacing: 0.1em;
            text-shadow: 0 0 10px rgba(181, 124, 255, 0.8);
        }
        
        @media (max-width: 768px) {
            .container {
                padding: 1rem;
            }
            
            .form-card {
                padding: 1.5rem;
            }
            
            .form-grid {
                flex-direction: column;
            }
            
            .form-group {
                flex: 1 1 100%;
            }
            
            .result-grid {
                flex-direction: column;
            }
            
            .result-card {
                flex: 1 1 100%;
            }
            
            h1 {
                font-size: 2rem;
            }
        }
        
        @media (max-width: 480px) {
            .form-card {
                padding: 1rem;
            }
            
            button {
                width: 100%;
                padding: 0.875rem 2rem;
                font-size: 1rem;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>AI STORY BATTLE ARENA</h1>
            <p class="subtitle">Multi-Agent Storytelling System</p>
        </div>
        
        <div class="form-card">
            <form id="storyForm">
                <div class="form-grid">
                    <div class="form-group">
                        <label for="name">Story Name/Title</label>
                        <input type="text" id="name" name="name" required value="The Quest">
                    </div>
                    
                    <div class="form-group">
                        <label for="genre">Genre</label>
                        <select id="genre" name="genre" required>
                            <option value="fantasy">Fantasy</option>
                            <option value="sci-fi">Sci-Fi</option>
                            <option value="mystery">Mystery</option>
                            <option value="adventure">Adventure</option>
                            <option value="horror">Horror</option>
                            <option value="romance">Romance</option>
                        </select>
                    </div>
                    
                    <div class="form-group">
                        <label for="characters">Characters (comma-separated)</label>
                        <input type="text" id="characters" name="characters" required value="hero, mentor, villain">
                    </div>
                    
                    <div class="form-group">
                        <label for="theme">Theme</label>
                        <input type="text" id="theme" name="theme" required value="courage and friendship">
                    </div>
                    
                    <div class="form-group">
                        <label for="tone">Tone</label>
                        <select id="tone" name="tone" required>
                            <option value="adventurous">Adventurous</option>
                            <option value="dark">Dark</option>
                            <option value="light">Light</option>
                            <option value="mysterious">Mysterious</option>
                            <option value="epic">Epic</option>
                        </select>
                    </div>
                    
                    <div class="form-group">
                        <label for="length">Length</label>
                        <select id="length" name="length" required>
                            <option value="short">Short</option>
                            <option value="medium" selected>Medium</option>
                            <option value="long">Long</option>
                        </select>
                    </div>
                </div>
                
                <div class="checkbox-group">
                    <input type="checkbox" id="useRandomWords" name="useRandomWords">
                    <label for="useRandomWords">Add random words for inspiration</label>
                </div>
                
                <div class="checkbox-group">
                    <input type="checkbox" id="mockMode" name="mockMode">
                    <label for="mockMode">Use mock mode (no API calls)</label>
                </div>
                
                <div class="button-container">
                    <button type="submit" id="submitBtn">GENERATE STORY</button>
                </div>
            </form>
        </div>
        
        <div class="loading" id="loading">
            <div class="loading-spinner"></div>
            <p>Generating your story... This may take a moment.</p>
        </div>
        
        <div class="error" id="error"></div>
        
        <div class="result" id="result">
            <div class="result-grid">
                <div class="result-card">
                    <h3>📝 Original Story</h3>
                    <p id="originalStory"></p>
                </div>
                
                <div class="result-card">
                    <h3>🔄 Story with Plot Twist</h3>
                    <p class="twist-description" id="twistDescription"></p>
                    <p id="twistedStory"></p>
                </div>
                
                <div class="result-card">
                    <h3>⭐ Critic Evaluation</h3>
                    <div class="scores-container" id="scores"></div>
                    <div class="commentary-section">
                        <h4>Commentary</h4>
                        <p id="feedback"></p>
                    </div>
                </div>
                
                <div class="result-card">
                    <h3>✨ Refined Story</h3>
                    <p id="refinedStory"></p>
                </div>
            </div>
        </div>
    </div>
    
    <script>
        document.getElementById('storyForm').addEventListener('submit', async (e) => {
            e.preventDefault();
            
            const submitBtn = document.getElementById('submitBtn');
            const loading = document.getElementById('loading');
            const result = document.getElementById('result');
            const error = document.getElementById('error');
            
            // Reset UI
            submitBtn.disabled = true;
            loading.classList.add('show');
            result.classList.remove('show');
            error.classList.remove('show');
            
            // Collect form data
            const formData = {
                name: document.getElementById('name').value,
                genre: document.getElementById('genre').value,
                characters: document.getElementById('characters').value,
                theme: document.getElementById('theme').value,
                tone: document.getElementById('tone').value,
                length: document.getElementById('length').value,
                use_random_words: document.getElementById('useRandomWords').checked,
                mock: document.getElementById('mockMode').checked
            };
            
            try {
                const response = await fetch('/generate', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify(formData)
                });
                
                if (!response.ok) {
                    const errorData = await response.json().catch(() => ({error: 'Server error'}));
                    throw new Error(errorData.error || `Server error: ${response.status}`);
                }
                
                const data = await response.json();
                
                // Display results
                document.getElementById('originalStory').textContent = data.original_story || data.writer || 'N/A';
                const twistData = data.twist || {};
                const twistDesc = document.getElementById('twistDescription');
                if (twistDesc && twistData.twist_text) {
                    twistDesc.textContent = `Twist: ${twistData.twist_text}`;
                    twistDesc.style.display = 'block';
                } else {
                    twistDesc.style.display = 'none';
                }
                document.getElementById('twistedStory').textContent = twistData.revised_story || data.twist || 'N/A';
                document.getElementById('refinedStory').textContent = data.refined || 'N/A';
                const commentary = data.critic?.commentary || data.critic?.feedback || 'N/A';
                document.getElementById('feedback').textContent = commentary;
                
                // Display scores as RPG stat badges
                const scoresDiv = document.getElementById('scores');
                if (data.critic) {
                    scoresDiv.innerHTML = `
                        <div class="stat-badge">
                            <div class="stat-label">Creativity</div>
                            <div class="stat-value">${data.critic.creativity || 'N/A'}</div>
                        </div>
                        <div class="stat-badge">
                            <div class="stat-label">Coherence</div>
                            <div class="stat-value">${data.critic.coherence || 'N/A'}</div>
                        </div>
                        <div class="stat-badge">
                            <div class="stat-label">Engagement</div>
                            <div class="stat-value">${data.critic.engagement || 'N/A'}</div>
                        </div>
                        <div class="stat-badge">
                            <div class="stat-label">Overall</div>
                            <div class="stat-value">${data.critic.overall || 'N/A'}</div>
                        </div>
                    `;
                }
                
                result.classList.add('show');
                
                // Smooth scroll to results
                result.scrollIntoView({ behavior: 'smooth', block: 'start' });
                
            } catch (err) {
                console.error('Fetch error:', err);
                let errorMsg = 'Error: ' + err.message;
                if (err.message === 'Failed to fetch') {
                    errorMsg = 'Error: Cannot connect to server. Make sure Flask is running on port 8080. Run: python app.py';
                }
                error.textContent = errorMsg;
                error.classList.add('show');
            } finally {
                submitBtn.disabled = false;
                loading.classList.remove('show');
            }
        });
    </script>
</body>
</html>
"""


@app.route('/')
def index():
    """Render the main web UI."""
    return render_template_string(HTML_TEMPLATE)


@app.route('/generate', methods=['POST'])
def generate():
    """
    Generate story using the multi-agent pipeline.
    
    Expected JSON body:
    {
        "name": "Story title",
        "genre": "fantasy",
        "characters": "hero, villain",
        "theme": "courage",
        "tone": "adventurous",
        "length": "medium",
        "use_random_words": true,
        "mock": false
    }
    
    Returns JSON with writer, twist, critic, and refined story.
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({"error": "No JSON data provided"}), 400
        
        # Extract parameters
        name = data.get('name', 'The Quest')
        genre = data.get('genre', 'fantasy')
        characters = data.get('characters', 'hero, mentor, villain')
        theme = data.get('theme', 'courage and friendship')
        tone = data.get('tone', 'adventurous')
        length = data.get('length', 'medium')
        use_random_words = data.get('use_random_words', False)
        mock = data.get('mock', False)
        
        # Check if API key is available (unless mock mode)
        api_key = os.getenv("OPENAI_API_KEY")
        if not mock and not api_key:
            mock = True  # Auto-enable mock mode if no API key
        
        # Safety filter
        combined_input = f"{name} {genre} {characters} {theme} {tone}"
        is_safe, refusal = safety_filter(combined_input)
        if not is_safe:
            save_log("safety_filter", {"input": combined_input, "refusal": refusal})
            return jsonify({"error": refusal}), 400
        
        # Get random words if requested
        random_words = None
        if use_random_words:
            random_words = get_random_words(3)
        
        # Initialize agents
        writer = WriterAgent()
        twist = TwistAgent()
        critic = CriticAgent()
        refine = RefineAgent()
        
        # Step 1: Writer Agent
        story = writer.generate(
            name, genre, characters, theme, tone, length,
            random_words=random_words, mock=mock
        )
        save_log("writer", {"name": name, "genre": genre, "story": story})
        
        # Step 2: Twist Agent
        twist_result = twist.inject_twist(story, genre=genre, theme=theme, mock=mock)
        twist_text = twist_result.get("twist_text", "Plot twist added")
        twisted_story = twist_result.get("revised_story", story)
        save_log("twist", {
            "original_story": story,
            "twist_text": twist_text,
            "revised_story": twisted_story,
            "genre": genre,
            "theme": theme
        })
        
        # Step 3: Critic Agent
        evaluation = critic.evaluate(twisted_story, genre=genre, theme=theme, tone=tone, mock=mock)
        commentary = evaluation.get('commentary', evaluation.get('feedback', 'No commentary'))
        save_log("critic", {
            "story": twisted_story,
            "evaluation": evaluation,
            "genre": genre,
            "theme": theme,
            "tone": tone
        })
        
        # Step 4: Refine Agent
        refined_story = refine.refine(twisted_story, commentary, genre=genre, theme=theme, tone=tone, mock=mock)
        save_log("refine", {
            "original_story": twisted_story,
            "commentary": commentary,
            "refined_story": refined_story
        })
        
        # Update memory
        memory = load_memory()
        if "stories" not in memory:
            memory["stories"] = []
        from datetime import datetime
        memory["stories"].append({
            "name": name,
            "genre": genre,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "scores": {
                "creativity": evaluation['creativity'],
                "coherence": evaluation['coherence'],
                "engagement": evaluation['engagement'],
                "overall": evaluation['overall']
            }
        })
        save_memory(memory)
        
        # Return JSON response
        return jsonify({
            "original_story": story,
            "twist": {
                "twist_text": twist_text,
                "revised_story": twisted_story
            },
            "critic": evaluation,
            "refined": refined_story,
            "random_words": random_words
        })
        
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": f"Unexpected error: {str(e)}"}), 500


if __name__ == '__main__':
    port = int(os.getenv('PORT', 8080))
    app.run(host='0.0.0.0', port=port, debug=False)
