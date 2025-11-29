🏛️ AI Story Battle Arena

A multi-agent creative storytelling engine powered by OpenAI

✨ Overview

AI Story Battle Arena is an interactive storytelling system where multiple AI agents collaborate and compete to build engaging narratives. A story begins with a base creative draft, undergoes transformation through dramatic twists, receives structured literary critique, and finally becomes an improved refined version.

This project was built as part of the Google AI Agent Capstone (Nov 10–14, 2025) — submitted under the Freestyle Track.

🧠 Agents in the Arena

This system uses multiple coordinated agents:

Agent	Role
📝 Writer Agent	Generates original story from user input
🌀 Plot-Twist Agent	Produces surprising twist and integrates it into narrative
🧮 Critic Agent	Provides structured scoring & commentary
🔧 Refinement Agent	Produces final improved version of the story

Every agent has a customized prompt & behavior — they pass information sequentially, creating a narrative evolution.

🔮 Features

✔ Multi-agent pipeline
✔ Genre-adaptive story generation
✔ Integrated twist modification
✔ Literary critic scoring (JSON-structured)
✔ Long-term memory for personalization
✔ Logging of prompts, outputs, and evolution
✔ Mock mode for offline testing
✔ Web UI for interaction
✔ Console CLI mode
✔ Optional twist word constraints
✔ High variability with adjustable temperature

🏗️ Tech Stack

Python 3.10+

OpenAI API (Responses API)

Flask (web UI)

JSON for structured outputs

Regex & similarity detection

OS-level logs & score storage

🚀 Installation & Setup
1️⃣ Clone the repo
git clone https://github.com/<your-username>/story-battle-arena
cd story-battle-arena

2️⃣ Create virtualenv
python -m venv venv
source venv/bin/activate       # macOS / Linux
venv\Scripts\activate          # Windows

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Set API Key
export OPENAI_API_KEY="sk-..."

🎮 Run the Console Version
python story_battle_arena_openai.py


Choose:

Name

Genre

Characters

Theme

Tone

Optional word constraints

Mock mode (yes/no)

🌐 Run the Web UI
python app.py


Open in browser:

http://localhost:8080

🧩 Example Interaction

User provides:

genre = mystery
characters = detective and antique dealer
theme = hidden identities

System output:

Writer creates a detective noir story

Twist reveals a hidden identity

Critic scores the narrative across metrics

Refine agent improves pacing & clarity

Each output changes dramatically based on input.

🧪 Mock Mode

This project includes an offline testing mode:

MOCK mode? (y/N): y


No API calls — story text uses mock generators.
This allows development & debugging for free.

📊 Logging & Evaluation

The system stores:

logs/           # agent outputs by timestamp  
memory.json     # user-specific preferences  
scores.csv      # critic analytics over time  


This enables reproducibility and observability of generative decisions.

🛡️ Security

API keys are never stored in code

.gitignore prevents accidental exposure

Expected usage: From OPENAI_API_KEY environment variable
🏛️ AI Story Battle Arena

A multi-agent creative storytelling engine powered by OpenAI

✨ Overview

AI Story Battle Arena is an interactive storytelling system where multiple AI agents collaborate and compete to build engaging narratives. A story begins with a base creative draft, undergoes transformation through dramatic twists, receives structured literary critique, and finally becomes an improved refined version.

This project was built as part of the Google AI Agent Capstone (Nov 10–14, 2025) — submitted under the Freestyle Track.

🧠 Agents in the Arena

This system uses multiple coordinated agents:

Agent	Role
📝 Writer Agent	Generates original story from user input
🌀 Plot-Twist Agent	Produces surprising twist and integrates it into narrative
🧮 Critic Agent	Provides structured scoring & commentary
🔧 Refinement Agent	Produces final improved version of the story

Every agent has a customized prompt & behavior — they pass information sequentially, creating a narrative evolution.

🔮 Features

✔ Multi-agent pipeline
✔ Genre-adaptive story generation
✔ Integrated twist modification
✔ Literary critic scoring (JSON-structured)
✔ Long-term memory for personalization
✔ Logging of prompts, outputs, and evolution
✔ Mock mode for offline testing
✔ Web UI for interaction
✔ Console CLI mode
✔ Optional twist word constraints
✔ High variability with adjustable temperature

🏗️ Tech Stack

Python 3.10+

OpenAI API (Responses API)

Flask (web UI)

JSON for structured outputs

Regex & similarity detection

OS-level logs & score storage

🚀 Installation & Setup
1️⃣ Clone the repo
git clone https://github.com/<your-username>/story-battle-arena
cd story-battle-arena

2️⃣ Create virtualenv
python -m venv venv
source venv/bin/activate       # macOS / Linux
venv\Scripts\activate          # Windows

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Set API Key
export OPENAI_API_KEY="sk-..."

🎮 Run the Console Version
python story_battle_arena_openai.py


Choose:

Name

Genre

Characters

Theme

Tone

Optional word constraints

Mock mode (yes/no)

🌐 Run the Web UI
python app.py


Open in browser:

http://localhost:8080

🧩 Example Interaction

User provides:

genre = mystery
characters = detective and antique dealer
theme = hidden identities

System output:

Writer creates a detective noir story

Twist reveals a hidden identity

Critic scores the narrative across metrics

Refine agent improves pacing & clarity

Each output changes dramatically based on input.

🧪 Mock Mode

This project includes an offline testing mode:

MOCK mode? (y/N): y


No API calls — story text uses mock generators.
This allows development & debugging for free.

📊 Logging & Evaluation

The system stores:

logs/           # agent outputs by timestamp  
memory.json     # user-specific preferences  
scores.csv      # critic analytics over time  


This enables reproducibility and observability of generative decisions.

🛡️ Security

API keys are never stored in code

.gitignore prevents accidental exposure

Expected usage: From OPENAI_API_KEY environment variable
🏛️ AI Story Battle Arena

A multi-agent creative storytelling engine powered by OpenAI

✨ Overview

AI Story Battle Arena is an interactive storytelling system where multiple AI agents collaborate and compete to build engaging narratives. A story begins with a base creative draft, undergoes transformation through dramatic twists, receives structured literary critique, and finally becomes an improved refined version.

This project was built as part of the Google AI Agent Capstone (Nov 10–14, 2025) — submitted under the Freestyle Track.

🧠 Agents in the Arena

This system uses multiple coordinated agents:

Agent	Role
📝 Writer Agent	Generates original story from user input
🌀 Plot-Twist Agent	Produces surprising twist and integrates it into narrative
🧮 Critic Agent	Provides structured scoring & commentary
🔧 Refinement Agent	Produces final improved version of the story

Every agent has a customized prompt & behavior — they pass information sequentially, creating a narrative evolution.

🔮 Features

✔ Multi-agent pipeline
✔ Genre-adaptive story generation
✔ Integrated twist modification
✔ Literary critic scoring (JSON-structured)
✔ Long-term memory for personalization
✔ Logging of prompts, outputs, and evolution
✔ Mock mode for offline testing
✔ Web UI for interaction
✔ Console CLI mode
✔ Optional twist word constraints
✔ High variability with adjustable temperature

🏗️ Tech Stack

Python 3.10+

OpenAI API (Responses API)

Flask (web UI)

JSON for structured outputs

Regex & similarity detection

OS-level logs & score storage

🚀 Installation & Setup
1️⃣ Clone the repo
git clone https://github.com/<your-username>/story-battle-arena
cd story-battle-arena

2️⃣ Create virtualenv
python -m venv venv
source venv/bin/activate       # macOS / Linux
venv\Scripts\activate          # Windows

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Set API Key
export OPENAI_API_KEY="sk-..."

🎮 Run the Console Version
python story_battle_arena_openai.py


Choose:

Name

Genre

Characters

Theme

Tone

Optional word constraints

Mock mode (yes/no)

🌐 Run the Web UI
python app.py


Open in browser:

http://localhost:8080

🧩 Example Interaction

User provides:

genre = mystery
characters = detective and antique dealer
theme = hidden identities

System output:

Writer creates a detective noir story

Twist reveals a hidden identity

Critic scores the narrative across metrics

Refine agent improves pacing & clarity

Each output changes dramatically based on input.

🧪 Mock Mode

This project includes an offline testing mode:

MOCK mode? (y/N): y


No API calls — story text uses mock generators.
This allows development & debugging for free.

📊 Logging & Evaluation

The system stores:

logs/           # agent outputs by timestamp  
memory.json     # user-specific preferences  
scores.csv      # critic analytics over time  


This enables reproducibility and observability of generative decisions.

🛡️ Security

API keys are never stored in code

.gitignore prevents accidental exposure

Expected usage: From OPENAI_API_KEY environment variable
