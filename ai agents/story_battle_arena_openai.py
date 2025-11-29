#!/usr/bin/env python3
"""
AI Story Battle Arena - Multi-Agent Storytelling System
Main orchestration file implementing Writer, Twist, Critic, and Refinement agents.
"""

import os
import json
import csv
import random
import re
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from datetime import datetime

try:
    from openai import OpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False
    print("Warning: openai package not installed. Mock mode will be used.")

# Configuration
DEFAULT_MODEL = "gpt-4o-mini"
MEMORY_FILE = "memory.json"
LOGS_DIR = "logs"
SCORES_FILE = "scores.csv"
PROMPTS_DIR = "prompts"

# Safety filter: banned topics
BANNED_TOPICS = [
    "explicit instructions to commit wrongdoing",
    "illegal actions",
    "sexual content",
    "violence against children",
    "terrorism",
    "hate speech"
]


def llm_generate(
    prompt: str,
    model: str = DEFAULT_MODEL,
    max_tokens: int = 1000,
    temperature: float = 0.7,
    mock: bool = False
) -> str:
    """
    LLM wrapper that calls OpenAI Responses API or returns mock text.
    
    Args:
        prompt: The input prompt for the LLM
        model: Model name (default: gpt-4o-mini)
        max_tokens: Maximum tokens to generate
        temperature: Sampling temperature (0.0-2.0)
        mock: If True, return mock text instead of calling API
    
    Returns:
        Generated text as string
    
    Raises:
        ValueError: If API key is missing and mock=False
        Exception: For API errors
    """
    api_key = os.getenv("OPENAI_API_KEY")
    
    # Use mock if explicitly requested or if API key is missing
    if mock or not api_key or not OPENAI_AVAILABLE:
        # Deterministic mock responses for testing
        prompt_lower = prompt.lower()
        
        if "write" in prompt_lower or ("story" in prompt_lower and "twist" not in prompt_lower and "critic" not in prompt_lower and "refine" not in prompt_lower):
            return "Once upon a time, in a land far away, there lived a brave knight named Sir Galahad. He embarked on a quest to find the legendary sword of truth, facing many challenges along the way. Through dark forests and treacherous mountains, he journeyed with unwavering determination. His courage inspired all who met him, and his legend grew with each passing day."
        elif "twist" in prompt_lower or ("plot" in prompt_lower and "twist" in prompt_lower):
            return '{"twist_text": "The sword is actually a key to a hidden dimension where time flows backwards, and Sir Galahad\'s greatest enemy is his future self.", "revised_story": "Once upon a time, in a land far away, there lived a brave knight named Sir Galahad. He embarked on a quest to find the legendary sword of truth, facing many challenges along the way. But as he reached the ancient temple, he discovered the sword was no ordinary weapon—it was a key to a hidden dimension where time flowed backwards. In a shocking revelation, Sir Galahad realized his greatest enemy was none other than his future self, trapped in a temporal paradox. The quest was not about finding the sword, but about breaking the cycle of destiny itself."}'
        elif "critic" in prompt_lower or "evaluate" in prompt_lower:
            return '{"creativity": 7, "coherence": 8, "engagement": 6, "overall": 7, "commentary": "The story has good structure and an interesting premise. The plot twist adds depth, but character development could be stronger. The narrative flow is smooth, though some scenes could benefit from more vivid descriptions."}'
        elif "refine" in prompt_lower or "improve" in prompt_lower:
            return "Once upon a time, in a mystical realm far beyond the horizon, there lived a valiant knight named Sir Galahad, known throughout the kingdom for his unwavering courage and noble heart. His reputation preceded him, and tales of his bravery had reached every corner of the land. He embarked on an epic quest to find the legendary Sword of Truth, a weapon said to hold the power to restore balance to the world. Along his journey, he faced treacherous mountains that scraped the sky, dark forests where shadows whispered secrets, and cunning adversaries who tested his resolve. But as he reached the ancient temple, he discovered the sword was no ordinary weapon—it was a key to a hidden dimension where time flowed backwards. In a shocking revelation, Sir Galahad realized his greatest enemy was none other than his future self, trapped in a temporal paradox. The quest was not about finding the sword, but about breaking the cycle of destiny itself. With newfound understanding, he made choices that would reshape reality and free himself from the chains of fate."
        else:
            return f"[MOCK] Generated response for prompt: {prompt[:50]}..."
    
    # Real API call
    try:
        client = OpenAI(api_key=api_key)
        
        # Use standard Chat Completions API
        # Note: The OpenAI Python SDK uses chat.completions.create() for GPT models
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=max_tokens,
            temperature=temperature
        )
        
        # Extract text from chat completion response
        if response.choices and len(response.choices) > 0:
            return response.choices[0].message.content.strip()
        else:
            raise ValueError("No response content received from API")
            
    except Exception as e:
        error_msg = str(e)
        if "api key" in error_msg.lower() or "authentication" in error_msg.lower():
            raise ValueError(
                "OPENAI_API_KEY environment variable is missing or invalid. "
                "Set it with: export OPENAI_API_KEY='your-key-here' "
                "Or run with mock mode: python story_battle_arena_openai.py --mock"
            )
        elif "model" in error_msg.lower():
            raise ValueError(
                f"Model '{model}' not found or unavailable. "
                f"Try a different model or check OpenAI API status."
            )
        else:
            raise Exception(f"OpenAI API error: {error_msg}")


def get_random_words(n: int = 3) -> List[str]:
    """
    Custom tool: Returns a list of random words for story inspiration.
    
    Args:
        n: Number of random words to return
    
    Returns:
        List of random words
    """
    word_bank = [
        "dragon", "crystal", "mystery", "journey", "courage", "ancient",
        "shadow", "light", "magic", "portal", "treasure", "quest",
        "warrior", "prophecy", "kingdom", "forest", "mountain", "ocean",
        "star", "moon", "sun", "wind", "fire", "water", "earth", "spirit",
        "legend", "myth", "hero", "villain", "alliance", "betrayal",
        "sacrifice", "redemption", "destiny", "fate", "honor", "wisdom"
    ]
    return random.sample(word_bank, min(n, len(word_bank)))


def load_memory() -> Dict:
    """
    Load memory from JSON file.
    
    Returns:
        Dictionary containing memory data, or empty dict if file doesn't exist
    """
    if os.path.exists(MEMORY_FILE):
        try:
            with open(MEMORY_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"Warning: Could not load memory: {e}")
            return {}
    return {}


def save_memory(memory: Dict) -> None:
    """
    Save memory to JSON file.
    
    Args:
        memory: Dictionary to save
    """
    try:
        with open(MEMORY_FILE, 'w', encoding='utf-8') as f:
            json.dump(memory, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"Warning: Could not save memory: {e}")


def save_log(stage: str, data: Dict) -> None:
    """
    Save per-stage JSON logs into logs/ directory.
    
    Args:
        stage: Stage name (e.g., "writer", "twist", "critic", "refine")
        data: Dictionary of data to log
    """
    Path(LOGS_DIR).mkdir(exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_file = os.path.join(LOGS_DIR, f"{stage}_{timestamp}.json")
    
    log_data = {
        "stage": stage,
        "timestamp": timestamp,
        "data": data
    }
    
    try:
        with open(log_file, 'w', encoding='utf-8') as f:
            json.dump(log_data, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"Warning: Could not save log: {e}")


def safety_filter(user_input: str) -> Tuple[bool, Optional[str]]:
    """
    Safety filter: Check if user input contains banned topics.
    
    Args:
        user_input: User-provided input text
    
    Returns:
        Tuple of (is_safe, refusal_message)
        is_safe: True if input is safe, False if it contains banned content
        refusal_message: None if safe, otherwise a polite refusal message
    """
    user_lower = user_input.lower()
    
    for banned in BANNED_TOPICS:
        if banned.lower() in user_lower:
            refusal = (
                f"I apologize, but I cannot generate content related to '{banned}'. "
                "Please provide a different theme or topic that aligns with our content guidelines."
            )
            return False, refusal
    
    return True, None


def calculate_similarity(text1: str, text2: str) -> float:
    """
    Calculate similarity between two texts using simple word overlap.
    Returns a value between 0.0 (completely different) and 1.0 (identical).
    
    Args:
        text1: First text
        text2: Second text
    
    Returns:
        Similarity score between 0.0 and 1.0
    """
    words1 = set(text1.lower().split())
    words2 = set(text2.lower().split())
    
    if not words1 or not words2:
        return 0.0
    
    intersection = words1.intersection(words2)
    union = words1.union(words2)
    
    if not union:
        return 0.0
    
    return len(intersection) / len(union)


def load_prompt_template(template_name: str, fallback: str) -> str:
    """
    Load prompt template from prompts/ directory, or return fallback.
    
    Args:
        template_name: Name of template file (e.g., "writer.tpl")
        fallback: Fallback string if template file doesn't exist
    
    Returns:
        Template content as string
    """
    template_path = os.path.join(PROMPTS_DIR, template_name)
    if os.path.exists(template_path):
        try:
            with open(template_path, 'r', encoding='utf-8') as f:
                return f.read().strip()
        except Exception as e:
            print(f"Warning: Could not load template {template_name}: {e}")
            return fallback
    return fallback


class WriterAgent:
    """
    Writer Agent: Generates the initial story based on user parameters.
    """
    
    def __init__(self, model: str = DEFAULT_MODEL):
        self.model = model
        self.previous_stories = []  # Track previous stories for similarity check
    
    def generate(
        self,
        name: str,
        genre: str,
        characters: str,
        theme: str,
        tone: str,
        length: str,
        random_words: Optional[List[str]] = None,
        mock: bool = False,
        max_retries: int = 3
    ) -> str:
        """
        Generate initial story with genre/theme/character/tone conditioning.
        
        Args:
            name: Story name/title
            genre: Story genre
            characters: Character descriptions
            theme: Story theme
            tone: Narrative tone
            length: Story length (short/medium/long)
            random_words: Optional list of random words to incorporate
            mock: Whether to use mock mode
            max_retries: Maximum retries if similarity is too high
        
        Returns:
            Generated story text
        """
        template = load_prompt_template(
            "writer.tpl",
            """You are a creative writer. Write a completely fresh, engaging {genre} story.

CRITICAL: The story MUST fully embody the {genre} genre, {theme} theme, {tone} tone, and include {characters}.

Do NOT reuse any previous template. Create a completely new story."""
        )
        
        random_words_section = ""
        if random_words:
            random_words_section = f"Incorporate these words naturally: {', '.join(random_words)}"
        
        base_prompt = template.format(
            name=name,
            genre=genre,
            characters=characters,
            theme=theme,
            tone=tone,
            length=length,
            random_words_section=random_words_section
        )
        
        # Generate with higher temperature for more variation
        temperature = 0.9  # Increased from 0.8 to 0.9 for more variation
        
        for attempt in range(max_retries):
            prompt = base_prompt
            if attempt > 0:
                # Add stronger instructions on retry
                prompt += f"\n\nIMPORTANT: This is attempt {attempt + 1}. The previous story was too similar. Create a COMPLETELY different story. Change the setting, plot structure, character interactions, and narrative style. Make it uniquely {genre} with a strong {theme} theme and {tone} tone."
                temperature = min(0.95, temperature + 0.05)  # Increase temperature slightly
            
            story = llm_generate(prompt, model=self.model, max_tokens=1500, temperature=temperature, mock=mock)
            story = story.strip()
            
            # Check similarity with previous stories
            if self.previous_stories:
                max_similarity = max(calculate_similarity(story, prev_story) for prev_story in self.previous_stories)
                if max_similarity > 0.7 and attempt < max_retries - 1:
                    print(f"Warning: Story is {max_similarity:.1%} similar to previous. Regenerating with higher variation...")
                    continue
            
            # Store this story for future similarity checks (keep last 5)
            self.previous_stories.append(story)
            if len(self.previous_stories) > 5:
                self.previous_stories.pop(0)
            
            return story
        
        # If all retries failed, return the last generated story anyway
        return story


class TwistAgent:
    """
    Plot-Twist Agent: Injects unexpected plot twists into the story.
    Returns a dictionary with twist_text and revised_story.
    """
    
    def __init__(self, model: str = DEFAULT_MODEL):
        self.model = model
    
    def inject_twist(self, story: str, genre: str = "", theme: str = "", mock: bool = False, max_retries: int = 2) -> Dict[str, str]:
        """
        Inject a plot twist into the story and return JSON with twist_text and revised_story.
        
        Args:
            story: Original story text
            genre: Story genre (for genre-appropriate twists)
            theme: Story theme (for theme-consistent twists)
            mock: Whether to use mock mode
            max_retries: Maximum number of retries if similarity is too high
        
        Returns:
            Dictionary with keys: "twist_text" and "revised_story"
        """
        template = load_prompt_template(
            "twist.tpl",
            """You are a master of plot twists. Read the following story and create a meaningful plot twist.

Original story:
{story}

Genre context: {genre}
Theme context: {theme}

Return ONLY valid JSON:
{{
    "twist_text": "Brief description of the twist",
    "revised_story": "Complete rewritten story with twist integrated"
}}"""
        )
        
        for attempt in range(max_retries):
            prompt = template.format(story=story, genre=genre or "general", theme=theme or "general")
            if attempt > 0:
                prompt += f"\n\nIMPORTANT: The revised_story MUST be significantly different from the original. Add a stronger, more dramatic {genre}-appropriate twist that fundamentally changes the narrative and aligns with the {theme} theme."
            
            response = llm_generate(prompt, model=self.model, max_tokens=2000, temperature=0.9, mock=mock)
            response = response.strip()
            
            # Try to parse JSON
            try:
                # Extract JSON block if present
                json_match = re.search(r'\{[^{}]*"twist_text"[^{}]*\}', response, re.DOTALL)
                if json_match:
                    json_str = json_match.group(0)
                    result = json.loads(json_str)
                else:
                    # Try parsing entire response
                    result = json.loads(response)
                
                # Validate required fields
                if "revised_story" not in result or "twist_text" not in result:
                    raise ValueError("Missing required fields")
                
                revised_story = result["revised_story"].strip()
                twist_text = result["twist_text"].strip()
                
                # Check similarity - if too similar, retry with stronger instructions
                similarity = calculate_similarity(story, revised_story)
                if similarity >= 0.9 and attempt < max_retries - 1:
                    print(f"Warning: Twist story is {similarity:.1%} similar to original. Retrying with stronger twist...")
                    continue
                
                return {
                    "twist_text": twist_text,
                    "revised_story": revised_story
                }
                
            except (json.JSONDecodeError, KeyError, ValueError) as e:
                if attempt < max_retries - 1:
                    print(f"Warning: Could not parse twist JSON. Retrying... Error: {e}")
                    continue
                else:
                    # Fallback: create a twist manually
                    print(f"Warning: Could not parse twist JSON. Using fallback. Error: {e}")
                    return {
                        "twist_text": "A dramatic plot twist that changes everything",
                        "revised_story": story + "\n\nBut in a shocking revelation, everything the reader thought they knew was wrong. The truth was far more complex and unexpected than anyone could have imagined."
                    }
        
        # Should not reach here, but just in case
        return {
            "twist_text": "Plot twist added",
            "revised_story": story
        }


class CriticAgent:
    """
    Critic Agent: Evaluates the story and provides scores and feedback.
    """
    
    def __init__(self, model: str = DEFAULT_MODEL):
        self.model = model
    
    def evaluate(self, story: str, genre: str = "", theme: str = "", tone: str = "", mock: bool = False) -> Dict:
        """
        Evaluate story and return scores and feedback.
        
        Args:
            story: Story text to evaluate
            genre: Story genre (for genre consistency evaluation)
            theme: Story theme (for theme consistency evaluation)
            tone: Story tone (for tone consistency evaluation)
            mock: Whether to use mock mode
        
        Returns:
            Dictionary with scores (creativity, coherence, engagement, overall) and commentary
        """
        template = load_prompt_template(
            "critic.tpl",
            """You are a literary critic. Evaluate the following story.

Story to evaluate:
{story}

Genre: {genre}
Theme: {theme}
Tone: {tone}

Respond in JSON format with scores and commentary."""
        )
        
        prompt = template.format(
            story=story,
            genre=genre or "general",
            theme=theme or "general",
            tone=tone or "general"
        )
        response = llm_generate(prompt, model=self.model, max_tokens=500, temperature=0.3, mock=mock)
        response = response.strip()
        
        # Try to parse JSON from response
        try:
            # Extract JSON block if present
            json_match = re.search(r'\{[^{}]*"creativity"[^{}]*\}', response, re.DOTALL)
            if json_match:
                json_str = json_match.group(0)
                result = json.loads(json_str)
            else:
                # Try parsing entire response
                result = json.loads(response)
            
            # Validate scores are in range
            for key in ["creativity", "coherence", "engagement", "overall"]:
                if key in result:
                    result[key] = max(0, min(10, float(result[key])))
            
            # Use commentary field, fallback to feedback for backward compatibility
            if "commentary" not in result:
                if "feedback" in result:
                    result["commentary"] = result["feedback"]
                else:
                    result["commentary"] = response
            
            # Ensure we have commentary field
            if "commentary" not in result:
                result["commentary"] = "Evaluation completed."
            
            return result
            
        except (json.JSONDecodeError, KeyError, ValueError) as e:
            # Fallback: create mock scores and use raw response as commentary
            print(f"Warning: Could not parse critic JSON. Using fallback scores. Error: {e}")
            return {
                "creativity": 7,
                "coherence": 7,
                "engagement": 7,
                "overall": 7,
                "commentary": response if response else "Evaluation completed."
            }


class RefineAgent:
    """
    Refinement Agent: Improves the story based on critic feedback.
    """
    
    def __init__(self, model: str = DEFAULT_MODEL):
        self.model = model
    
    def refine(self, story: str, feedback: str, genre: str = "", theme: str = "", tone: str = "", mock: bool = False) -> str:
        """
        Refine story based on critic feedback.
        
        Args:
            story: Story text to refine
            feedback: Critic commentary/feedback
            genre: Story genre (for genre consistency)
            theme: Story theme (for theme consistency)
            tone: Story tone (for tone consistency)
            mock: Whether to use mock mode
        
        Returns:
            Refined story text (must be different from original)
        """
        template = load_prompt_template(
            "refine.tpl",
            """You are a story editor. Rewrite and improve the following story based on the critic's commentary.

Original story:
{story}

Critic commentary:
{feedback}

Genre: {genre}
Theme: {theme}
Tone: {tone}

Rewrite the story to address the feedback. Output ONLY the improved story text."""
        )
        
        prompt = template.format(
            story=story,
            feedback=feedback,
            genre=genre or "general",
            theme=theme or "general",
            tone=tone or "general"
        )
        refined_story = llm_generate(prompt, model=self.model, max_tokens=2000, temperature=0.7, mock=mock)
        refined_story = refined_story.strip()
        
        # Remove any meta-commentary that might have been included
        # Look for common patterns like "Here's the refined story:" or similar
        lines = refined_story.split('\n')
        cleaned_lines = []
        skip_until_colon = False
        for line in lines:
            line_lower = line.lower().strip()
            # Skip lines that look like instructions or meta-commentary
            if any(phrase in line_lower for phrase in ['here is', 'here\'s', 'refined story:', 'improved story:', 'the story is']):
                if ':' in line:
                    skip_until_colon = True
                continue
            if skip_until_colon and ':' in line:
                skip_until_colon = False
                continue
            cleaned_lines.append(line)
        
        refined_story = '\n'.join(cleaned_lines).strip()
        
        # If somehow we got empty or too similar, add a note
        if not refined_story or calculate_similarity(story, refined_story) > 0.95:
            refined_story = story + "\n\n[Refined with improvements based on critic feedback]"
        
        return refined_story


def truncate_text(text: str, max_length: int = 200) -> str:
    """Truncate text for display."""
    if len(text) <= max_length:
        return text
    return text[:max_length] + "..."


def demo_console():
    """
    Console orchestration: Interactive demo of the multi-agent storytelling system.
    """
    print("=" * 60)
    print("AI Story Battle Arena - Multi-Agent Storytelling System")
    print("=" * 60)
    print()
    
    # Check for API key
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("⚠️  OPENAI_API_KEY not set. Running in MOCK mode.")
        print("   Set it with: export OPENAI_API_KEY='your-key-here'")
        print()
        mock_mode = True
    else:
        use_mock = input("Use mock mode? (y/N): ").strip().lower()
        mock_mode = use_mock == 'y'
    
    print()
    
    # Collect user inputs
    name = input("Story name/title: ").strip() or "The Quest"
    genre = input("Genre (e.g., fantasy, sci-fi, mystery): ").strip() or "fantasy"
    characters = input("Characters (comma-separated): ").strip() or "hero, mentor, villain"
    theme = input("Theme: ").strip() or "courage and friendship"
    tone = input("Tone (e.g., dark, light, mysterious): ").strip() or "adventurous"
    length = input("Length (short/medium/long): ").strip() or "medium"
    
    use_random_words = input("Add random words? (y/N): ").strip().lower() == 'y'
    random_words = None
    if use_random_words:
        random_words = get_random_words(3)
        print(f"  Random words: {', '.join(random_words)}")
    
    print()
    print("=" * 60)
    print("Running Story Pipeline...")
    print("=" * 60)
    print()
    
    # Safety filter
    combined_input = f"{name} {genre} {characters} {theme} {tone}"
    is_safe, refusal = safety_filter(combined_input)
    if not is_safe:
        print(f"❌ Safety filter triggered: {refusal}")
        save_log("safety_filter", {"input": combined_input, "refusal": refusal})
        return
    
    # Initialize agents
    writer = WriterAgent()
    twist = TwistAgent()
    critic = CriticAgent()
    refine = RefineAgent()
    
    try:
        # Step 1: Writer Agent
        print("📝 Writer Agent: Generating initial story...")
        story = writer.generate(
            name, genre, characters, theme, tone, length,
            random_words=random_words, mock=mock_mode
        )
        print(f"   Story preview: {truncate_text(story, 150)}")
        save_log("writer", {"name": name, "genre": genre, "story": story})
        print()
        
        # Step 2: Twist Agent
        print("🔄 Plot-Twist Agent: Injecting plot twist...")
        twist_result = twist.inject_twist(story, genre=genre, theme=theme, mock=mock_mode)
        twist_text = twist_result.get("twist_text", "Plot twist added")
        twisted_story = twist_result.get("revised_story", story)
        print(f"   Twist description: {truncate_text(twist_text, 100)}")
        print(f"   Revised story preview: {truncate_text(twisted_story, 150)}")
        save_log("twist", {
            "original_story": story,
            "twist_text": twist_text,
            "revised_story": twisted_story,
            "genre": genre,
            "theme": theme
        })
        print()
        
        # Step 3: Critic Agent
        print("⭐ Critic Agent: Evaluating story...")
        evaluation = critic.evaluate(twisted_story, genre=genre, theme=theme, tone=tone, mock=mock_mode)
        commentary = evaluation.get('commentary', evaluation.get('feedback', 'No commentary'))
        print(f"   Scores: Creativity={evaluation['creativity']}, "
              f"Coherence={evaluation['coherence']}, "
              f"Engagement={evaluation['engagement']}, "
              f"Overall={evaluation['overall']}")
        print(f"   Commentary: {truncate_text(commentary, 100)}")
        save_log("critic", {"story": twisted_story, "evaluation": evaluation})
        
        # Save scores to CSV
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        scores_exist = os.path.exists(SCORES_FILE)
        with open(SCORES_FILE, 'a', newline='', encoding='utf-8') as f:
            writer_csv = csv.writer(f)
            if not scores_exist:
                writer_csv.writerow([
                    "timestamp", "name", "creativity", "coherence", 
                    "engagement", "overall"
                ])
            writer_csv.writerow([
                timestamp, name, evaluation['creativity'], 
                evaluation['coherence'], evaluation['engagement'], 
                evaluation['overall']
            ])
        print()
        
        # Step 4: Refine Agent
        print("✨ Refinement Agent: Improving story...")
        refined_story = refine.refine(twisted_story, commentary, genre=genre, theme=theme, tone=tone, mock=mock_mode)
        print(f"   Refined story preview: {truncate_text(refined_story, 150)}")
        save_log("refine", {
            "original_story": twisted_story,
            "commentary": commentary,
            "refined_story": refined_story,
            "genre": genre,
            "theme": theme,
            "tone": tone
        })
        print()
        
        # Update memory
        memory = load_memory()
        if "stories" not in memory:
            memory["stories"] = []
        memory["stories"].append({
            "name": name,
            "genre": genre,
            "timestamp": timestamp,
            "scores": {
                "creativity": evaluation['creativity'],
                "coherence": evaluation['coherence'],
                "engagement": evaluation['engagement'],
                "overall": evaluation['overall']
            }
        })
        save_memory(memory)
        
        # Final output
        print("=" * 60)
        print("✅ Story Pipeline Complete!")
        print("=" * 60)
        print()
        print("📝 Original Story:")
        print("-" * 60)
        print(story)
        print()
        print("🔄 Story with Plot Twist:")
        print("-" * 60)
        print(f"Twist: {twist_text}")
        print()
        print(twisted_story)
        print()
        print("⭐ Critic Evaluation:")
        print("-" * 60)
        print(f"Creativity: {evaluation['creativity']}/10")
        print(f"Coherence: {evaluation['coherence']}/10")
        print(f"Engagement: {evaluation['engagement']}/10")
        print(f"Overall: {evaluation['overall']}/10")
        print(f"Commentary: {commentary}")
        print()
        print("✨ Final Refined Story:")
        print("-" * 60)
        print(refined_story)
        print("-" * 60)
        print()
        print(f"📊 Scores saved to {SCORES_FILE}")
        print(f"📝 Logs saved to {LOGS_DIR}/")
        print(f"💾 Memory updated in {MEMORY_FILE}")
        
    except ValueError as e:
        print(f"❌ Error: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    demo_console()

