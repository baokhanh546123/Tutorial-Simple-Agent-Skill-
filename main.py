import subprocess
import google.generativeai as genai
from dotenv import load_dotenv
from pathlib import Path
import os

# Load env
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_KEY"))

# === 1. Load SKILL.md ===
try:
    skill_spec = Path("SKILL.md").read_text('utf-8')
    brand_voice = Path("references/brand_voice.txt").read_text('utf-8')

    if not any(skill_spec , brand_voice):
        print('Missing file')
except Exception as e : 
    print(e)

    
# === 4. Fetch raw news using skill executor ===
def fetch_news(url):
    result = subprocess.run(
        ["python", "scripts/fetch_news.py", url],
        capture_output=True,
        text=True
    )
    return result.stdout.strip()

# === 5. Agent reasoning + summarization ===
def run_agent(url):
    raw_news = fetch_news(url)

    prompt = f"""
    You are AI Agent follow to usecase
    {skill_spec}

    Voice Company:
    {brand_voice}

    Raws Contents:
    {raw_news}

    Return to the best summarize
    """

    model = genai.GenerativeModel("gemini-2.5-flash")
    response = model.generate_content(prompt)
    
    with open(Path("assets/summary_template.md") , 'a' , encoding='utf-8') as file : 
        file.write("\n\n---\n\n")
        file.write(response.text)
    return response.text

# === 6. Run ===
if __name__ == "__main__":
    while True:
        url = input("Input URL news : ")
        if url == 'exit':
            import sys 
            sys.exit(1)

        result = run_agent(url)
        print("\n===== KẾT QUẢ =====\n")
        print(result)

        