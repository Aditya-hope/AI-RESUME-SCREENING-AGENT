import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from read_resume import read_resume


load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("api error")
client=Groq(api_key=my_api_key)
model="openai/gpt-oss-120b"


from pydantic import BaseModel
class Extract(BaseModel):
    Candidate_Name:str
    skills:str
    work_experience:str
    Education:str
    Certifications:str
    Projects:str

schema=Extract.model_json_schema()
response_format={
    "type":"json_object"
}
import json

resume_folder = Path("data/data/data/INFORMATION-TECHNOLOGY")
pdf_files = list(resume_folder.glob("*.pdf"))[:3]

print("Total PDFs found:", len(pdf_files))
for pdf_path in pdf_files:
    print(f"Processing: {pdf_path.name}")
    output_path = Path("output") / f"{pdf_path.stem}.json"
    if output_path.exists():
        print(f"Already processed: {pdf_path.name}")
        continue
    try:
        resume_text = read_resume(pdf_path)
        system_prompt=f"""extract the Information Candidate name ,skills,work experience education,certification,projects strictly based on the schema{schema} and give me in json format"""

        message_system={
            "role":"system",
            "content":system_prompt
        }

    # pdf_path=Path("data/data/data/INFORMATION-TECHNOLOGY/10089434.pdf")
    # resume_text=read_resume(pdf_path)
    # # print(resume_text)

        prompt=f""" This is a resume text please extract the require information from this {resume_text}"""
        message={
            "role":"user",
            "content":prompt
        }
        messages=[message_system,message]
        response=client.chat.completions.create(model=model,messages=messages,response_format=response_format)
        answer=response.choices[0].message.content
    # print(answer)

        import json

        answer = response.choices[0].message.content

        candidate = Extract.model_validate_json(answer)

    
        output_path.parent.mkdir(parents=True, exist_ok=True)

        with open(output_path, "w", encoding="utf-8") as file:
            json.dump(candidate.model_dump(), file, indent=4, ensure_ascii=False)

        print("Candidate information saved successfully!")

    except Exception as e:
        print(f"Failed to process {pdf_path.name}: {e}")
        continue