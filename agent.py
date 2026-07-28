from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()



groq_client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def ask_groq(messages, system_prompt):
    messages_to_send = [
        {
            "role": "system",
            "content": system_prompt
        }
    ] + messages

    response = groq_client.chat.completions.create(
        messages= messages_to_send,
        model="llama-3.3-70b-versatile",
        max_completion_tokens=2048
    )

    return response