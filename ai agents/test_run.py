#!/usr/bin/env python3
"""Quick test script to verify the program runs"""

import sys
import os

print("Testing imports...")
try:
    from story_battle_arena_openai import (
        WriterAgent, TwistAgent, CriticAgent, RefineAgent,
        get_random_words, llm_generate
    )
    print("✅ All imports successful!")
except Exception as e:
    print(f"❌ Import error: {e}")
    sys.exit(1)

print("\nTesting mock mode...")
try:
    result = llm_generate("Test prompt", mock=True)
    print(f"✅ Mock mode works! Got: {result[:50]}...")
except Exception as e:
    print(f"❌ Mock mode error: {e}")
    sys.exit(1)

print("\nTesting random words tool...")
try:
    words = get_random_words(3)
    print(f"✅ Random words tool works! Got: {words}")
except Exception as e:
    print(f"❌ Random words error: {e}")
    sys.exit(1)

print("\n✅ All tests passed! The program should work now.")
print("\nTo run the full demo:")
print("  python story_battle_arena_openai.py")

