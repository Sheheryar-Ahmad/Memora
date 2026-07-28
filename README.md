# Memora

Memora is a Streamlit-based web application that implements a conversational AI assistant with long-term memory. It leverages **Groq** for high-speed LLM inference and **Mem0** for personalized, persistent long-term memory.

With Memora, the assistant learns details about users over time, storing key facts and retrieving them dynamically during subsequent chat sessions to deliver context-aware, personalized responses.

---

## Features

- **Multi-User Profiles**: Create and switch between different user profiles. Each user has an isolated long-term memory store.
- **Dynamic Memory Retrieval**: Before answering, the system queries Mem0 to search for relevant memories related to the user's message.
- **Implicit Learning**: User interactions are automatically parsed and saved to their Mem0 long-term memory profile in the background.
- **Llama 3 powered by Groq**: Uses the state-of-the-art `llama-3.3-70b-versatile` model via Groq for natural and intelligent conversation.
- **Interactive UI**: A sleek, user-friendly chat interface built with Streamlit.

---

## Project Structure

- **`app.py`**: The Streamlit entrypoint. Manages the frontend UI (sidebar, chat history, input field) and coordinates the memory retrieval, LLM generation, and memory storage.
- **`agent.py`**: Integrates with the Groq SDK to send formatted chat messages and system prompts to the `llama-3.3-70b-versatile` model.
- **`tools.py`**: Contains helper functions that interface with the Mem0 API to create user profiles, list users, add memories, search memories, and format memory logs.
- **`config.py`**: Loads environment variables from a `.env` file and validates that the required API keys are configured.
- **`requirements.txt`**: List of Python package dependencies (Streamlit, Groq, Mem0, python-dotenv, etc.).
- **`.gitignore`**: Configured to ignore virtual environments, local caches, and the `.env` secret file.

---

## Installation & Setup

### 1. Clone or Open the Project
Ensure you are in the project root directory.

### 2. Set Up a Virtual Environment (Optional but Recommended)
```bash
python -m venv .venv
# On Windows (PowerShell):
.venv\Scripts\Activate.ps1
# On macOS/Linux:
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Create a file named `.env` in the root directory of the project and add your API keys:

```ini
GROQ_API_KEY=your_groq_api_key_here
mem0_API_KEY=your_mem0_api_key_here
```

---

## Running the Application

Start the Streamlit development server by running:

```bash
streamlit run app.py
```

This will launch the app in your default web browser (usually at `http://localhost:8501`).

---

## How It Works

1. **User Selection**: Choose an existing user from the sidebar dropdown or input a name to create a new user profile.
2. **Context Retrieval**: When you send a message, the app searches Mem0's database for the top 5 most relevant memories for the active user.
3. **Prompt Engineering**: Retrieved memories are formatted and injected into the LLM system prompt as background context.
4. **Natural Interaction**: The Llama 3 model evaluates if the memories are relevant to your query and utilizes them naturally in the response.
5. **Memory Learning**: The system automatically adds the new message to Mem0, which extract entities, facts, and preferences to build the user's profile over time.
