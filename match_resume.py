
import json
from pathlib import Path

# Load job requirements
job_path = Path("output/job_requirements.json")

with open(job_path, "r", encoding="utf-8") as file:
    job = json.load(file)

print("Job Title:", job["job_title"])
print("Required Skills:", job["required_skills"])


# Find candidate JSON files
output_folder = Path("output")

candidate_files = [
    file for file in output_folder.glob("*.json")
    if file.name != "job_requirements.json"
]

print("\nTotal candidates:", len(candidate_files))

for candidate_file in candidate_files:

    with open(candidate_file, "r", encoding="utf-8") as file:
        candidate = json.load(file)

    candidate_skills = candidate["skills"].lower()

    matched_skills = []
    missing_skills = []

    for skill in job["required_skills"]:

        if skill.lower() in candidate_skills:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

   

    total_required = len(job["required_skills"])

    if total_required > 0:
        match_percentage = (
            len(matched_skills) / total_required
        ) * 100
    else:
        match_percentage = 0

    print("\n" + "=" * 45)
    print("CANDIDATE REPORT")
    print("=" * 45)

    print("Candidate:", candidate["Candidate_Name"] or "Not Provided")
    print("Match Percentage:", f"{match_percentage:.2f}%")

    print("\nMatched Skills:")
    for skill in matched_skills:
        print("  +", skill)

    print("\nMissing Skills:")
    for skill in missing_skills:
        print("  -", skill)

    print("=" * 45)
