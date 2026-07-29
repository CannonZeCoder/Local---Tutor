# LocalTutor

A local AI tutoring chatbot powered by [Ollama](https://ollama.com). Uses the `qwen3.5` model with adjusted temperature for math/STEM topics vs general conversation.
## NOTES --- VERY VERY IMPORTANT
- Unfinished, it will have a gui
- Plans to be done pre 2027
- Variable model download will be implemented
  
## Prerequisites

- Python 3.10+
- [Ollama](https://ollama.com/download) installed and running locally

## Setup

1. Clone this repository:

   ```bash
   git clone https://github.com/YOUR_USERNAME/LocalTutor.git
   cd LocalTutor
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

   Or run the setup script (installs packages and pulls the model):

   ```bash
   python setup.py
   ```

3. Start chatting:

   ```bash
   python chat.py
   ```

## Usage

Type your question at the `You:` prompt. The tutor uses a lower temperature for math, coding, and STEM topics, and a higher temperature for general conversation.

Type `Ctrl+C` to exit.

## Project structure

- `chat.py` — Interactive chat loop
- `setup.py` — Installs dependencies and pulls the Ollama model
- `requirements.txt` — Python package dependencies
