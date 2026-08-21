from crewai import Crew, Process
from pdf_parser import extract_text_from_pdf
from agents import ats_scanner_agent
from tasks import ats_scan_task

def run_resume_review(pdf_path, job_description):
    # Extract text from the resume PDF
    resume_text = extract_text_from_pdf(pdf_path)
    if "Error reading PDF" in resume_text:
        return resume_text

    # Assemble the Crew
    crew = Crew(
        agents=[ats_scanner_agent],
        tasks=[ats_scan_task],
        process=Process.sequential,
        verbose=True
    )

    # Kick off the execution
    result = crew.kickoff(inputs={
        "resume_text": resume_text,
        "job_description": job_description
    })

    return result.raw

if __name__ == "__main__":
    print("CrewAI Task defined successfully!")