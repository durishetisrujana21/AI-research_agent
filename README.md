# AI Research Agent (Groq + Tavily)

The public link:https://ai-research-agent-3-b6av.onrender.com/

This project is a simple AI Research Agent built using:

- Groq API (LLM)
- Tavily API (Web Search)
- Python

The agent:
1. Takes a research topic
2. Generates search queries
3. Searches the web
4. Summarizes information
5. Produces a structured research report

---

## 📁 Project Structure

ai-research-agent/
│
├── agent.py
├── .env
├── requirements.txt
├── .gitignore
└── README.md

---

## ⚙️ Setup Instructions

1. Clone the repository:

git clone https://github.com/yourusername/ai-research-agent.git

2. Go into the project folder:

cd ai-research-agent

3. Create virtual environment:

python -m venv venv

4. Activate environment:

Windows:
venv\Scripts\activate

Mac/Linux:
source venv/bin/activate

5. Install dependencies:

pip install -r requirements.txt

6. Create a `.env` file and add:

GROQ_API_KEY=your_key_here
TAVILY_API_KEY=your_key_here

7. Run the project:

python agent.py

---

## 🚀 Example

Enter research topic:
Future of AI in healthcare

The agent will generate a structured research report.

---

## 🛠 Technologies Used

- Python
- Groq API
- Tavily API
- VS Code
- Git & GitHub
