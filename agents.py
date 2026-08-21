import os
from dotenv import load_dotenv
from crewai import Agent, LLM

# Load environment variables from .env file
load_dotenv()

# Initialize Groq LLM via CrewAI with cache parameter stripping enabled
import litellm
litellm.set_verbose = True

llm = LLM(
    model="groq/llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
    drop_params=True  # Drops parameters like cache_breakpoint that Groq doesn't support
)

# ATS Scanner Agent Definition
ats_scanner_agent = Agent(
    role="ATS Resume Scanner",

    goal="""
    Analyze the resume against the job description and produce a structured report with:

    1. ATS Match Score (%)
    2. Overall Verdict (Excellent / Good / Average / Poor)
    3. Top Strengths (bullet points)
    4. Missing Skills (bullet points)
    5. Resume Improvements (bullet points)
    6. Final Recommendation

    Keep the response clean and well-organized using headings and bullet points.
    """,

    backstory="""
    You are a senior ATS recruiter and resume reviewer.
    Your reports are concise, professional, and easy to read.
    Always organize your analysis into clear sections instead of long paragraphs.
    """,

    verbose=True,
    llm=llm
)

print("CrewAI Agent defined successfully!")