import os
from groq import Groq
from mem0 import MemoryClient
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

mem0_API_KEY = os.getenv("mem0_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY NOT FOUND")

if not mem0_API_KEY:
    raise ValueError("mem0_API_KEY NOT FOUND")
