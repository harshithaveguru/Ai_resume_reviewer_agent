from crewai import Task
from agents import ats_scanner_agent

# Task: Analyze Resume against Job Description
ats_scan_task = Task(
description=(
    "Analyze the provided resume against the job description.\n\n"
    "Resume:\n{resume_text}\n\n"
    "Job Description:\n{job_description}\n\n"

    "Return the analysis in the following format:\n\n"

    "🎯 ATS Match Score: XX%\n\n"

    "🟢 Overall Verdict:\n"
    "- Excellent / Good / Average / Poor\n\n"

    "💪 Strengths:\n"
    "- Bullet points\n\n"

    "❌ Missing Skills:\n"
    "- Bullet points\n\n"

    "💡 Resume Improvements:\n"
    "- Bullet points\n\n"

    "✅ Final Recommendation:\n"
    "- Short recommendation on whether the candidate is suitable for the role."
),
    expected_output=(
    "A clean, structured resume analysis with headings, bullet points, ATS Match Score, Overall Verdict, Strengths, Missing Skills, Resume Improvements, and Final Recommendation."
),
    agent=ats_scanner_agent
)

print("CrewAI Task defined successfully!")