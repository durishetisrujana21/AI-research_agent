import os
from groq import Groq
from tavily import TavilyClient
from dotenv import load_dotenv

# ---------------------------------
# Load API Keys from .env
# ---------------------------------
load_dotenv()  # Works locally

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found. Set it in environment variables.")

if not TAVILY_API_KEY:
    raise ValueError("TAVILY_API_KEY not found. Set it in environment variables.")

groq_client = Groq(api_key=GROQ_API_KEY)
tavily_client = TavilyClient(api_key=TAVILY_API_KEY)



# ---------------------------------
# Function: Ask Groq (LLM)
# ---------------------------------
def ask_groq(system_prompt, user_prompt):
    response = groq_client.chat.completions.create(
        model="llama-3.1-8b-instant",


        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.3
    )
    return response.choices[0].message.content


# ---------------------------------
# Function: Search the Web
# ---------------------------------
def search_web(query):
    response = tavily_client.search(
        query=query,
        search_depth="advanced",
        max_results=2
    )
    return response["results"]


# ---------------------------------
# Main Research Agent
# ---------------------------------
def research_agent(topic):

    print("\n🔹 Step 1: Generating search queries...")
    queries_text = ask_groq(
        "You are a research planner.",
        f"Generate 2 clear web search queries for this topic:\n{topic}"
    )

    print("\n🔹 Step 2: Searching the web...")
    all_results = []
    sources = []

    for q in queries_text.split("\n")[:2]:
        if q.strip():
            results = search_web(q)
            for r in results:
                content = r.get("content", "")
                shortened = content[:400]
                formatted = f"Title: {r.get('title')}\nContent: {shortened}\n\n"
                all_results.append(formatted)

                # Collect source URLs
                url = r.get("url")
                if url and url not in sources:
                    sources.append(url)

    print("\n🔹 Step 3: Summarizing information...")
    summary = ask_groq(
        "You are a professional research analyst.",
        f"Summarize the following research data clearly:\n{''.join(all_results)}"
    )

    print("\n🔹 Step 4: Writing final report...")
    report = ask_groq(
        "You are an expert report writer.",
        f"Write a detailed structured research report with headings and bullet points:\n{summary}"
    )

    return report, sources




# ---------------------------------
# Run Program
# ---------------------------------
if __name__ == "__main__":
    topic = input("Enter research topic: ")
    final_report = research_agent(topic)

    print("\n================ FINAL REPORT ================\n")
    print(final_report)
