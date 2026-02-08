---
Name: news-summarizer

Description: Fetches the latest news from a provided website and summarizes the content according to company standards.
Model: gemini-flash-2.5
Version: 1.0.0
---

# Objectives
This skill enables the agent to access news URLs, extract key content, and present a professional summary.
# Workflow
1. Validate the user-provided URL for existence and domain authorization.
2. Use the python tool to execute `scripts/fetch_news.py`  with the URL parameter.
3. Read the `references/brand_voice.txt` file to understand the required summary style.
# Output Format
1. News Title (Bold, large header style)
2. News Content (Capitalize the first letter and use 3–5 bullet points)
3. Quick Insights (Based on company standards)