🤖 Local CLI Chatbot (Hugging Face)

A simple command-line chatbot built using Hugging Face Transformers.
This project demonstrates how to load a local language model, maintain short-term memory, and have interactive conversations directly in the terminal.

✨ Features

🧠 Conversation Memory → Keeps track of the last few turns for context

⚡ Runs Locally → No API keys required, runs on CPU (GPU optional)

🛠️ Modular Code → Clean separation into model_loader, chat_memory, and interface

💬 Multi-turn Chat → Coherent dialogue with a sliding window memory

🎯 Customizable → Easily switch between models like DialoGPT or Flan-T5

📂 Project Structure
chatbot/
│── model_loader.py   # Loads Hugging Face model & tokenizer
│── chat_memory.py    # Sliding window chat memory
│── interface.py      # CLI chatbot interface
│── README.md         # Documentation

🚀 Setup Instructions
1. Clone Repository
git clone https://github.com/your-username/chatbot.git
cd chatbot

2. Create Virtual Environment (Optional but Recommended)
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # Linux/Mac

3. Install Dependencies
pip install -r requirements.txt


(If you don’t have a requirements.txt, just run:)

pip install transformers torch

▶️ Run the Chatbot
python interface.py

💡 Example Interaction
🤖 Local Chatbot (type /exit to quit)

User: What is the capital of France?
Bot: The capital of France is Paris.

User: And what about Italy?
Bot: The capital of Italy is Rome.

User: /exit
Exiting chatbot. Goodbye!

🔧 Switching Models

You can easily change models in model_loader.py.
For example:

def load_model(model_name="google/flan-t5-base"):
    return pipeline("text2text-generation", model=model_name)


For conversational style → microsoft/DialoGPT-small

For factual Q&A → google/flan-t5-base

🎥 Demo Video (Required for Assignment)

Show project structure

Walk through the code

Run a quick conversation demo

(Upload to YouTube/Google Drive and share the link in your submission.)

📌 Deliverables

✅ Source code (Python files)

✅ README with setup instructions

✅ Demo video link

✅ (Optional) Jupyter notebook for prototyping

🏆 Evaluation Criteria

Code correctness & modularity

Chatbot coherence & memory handling

Code quality & documentation

Demo video clarity

🔥 Ready to chat, learn, and explore NLP — all from your terminal!
