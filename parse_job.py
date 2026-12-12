
import os
import json
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel

class JobRequirements(BaseModel):
    job_title: str
    required_skills: list[str]
    preferred_skills: list[str]
    minimum_experience: str
    education: str
    responsibilities: list[str]

# Groq setup
load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key not found")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"


# Read job description
job_path = Path("jobs/python_developer.txt")
job_text = job_path.read_text(encoding="utf-8")


# Create schema
schema = JobRequirements.model_json_schema()

system_prompt = f"""
You are a job description information extraction assistant.

Extract the job requirements from the given job description.

Follow this JSON schema:
{schema}

Rules:
- Extract only information present in the job description.
- Keep required skills separate from preferred skills.
- Do not invent requirements.
- If information is missing, use an empty string or empty list.
- Return valid JSON.
"""

messages = [
    {
        "role": "system",
        "content": system_prompt
    },
    {
        "role": "user",
        "content": f"Extract the requirements from this job description:\n{job_text}"
    }
]


# Call Groq
response = client.chat.completions.create(
    model=model,
    messages=messages,
    response_format={"type": "json_object"}
)

answer = response.choices[0].message.content

# Validate using Pydantic
job = JobRequirements.model_validate_json(answer)

print(job)


# Save JSON
output_path = Path("output/job_requirements.json")
output_path.parent.mkdir(parents=True, exist_ok=True)

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(
        job.model_dump(),
        file,
        indent=4,
        ensure_ascii=False
    )

print(f"Job requirements saved to: {output_path}")
