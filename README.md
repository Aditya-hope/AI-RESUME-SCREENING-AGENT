# AI Resume Screening Agent

An AI-powered resume screening system built using Python, Groq LLMs, Pydantic, and PyMuPDF. The project extracts structured information from resumes and job descriptions, then compares candidate skills against job requirements.

## Features

- **PDF Resume Extraction:** Extracts text from PDF resumes using PyMuPDF.
- **AI-Based Resume Parsing:** Uses Groq LLMs to extract candidate information into structured fields.
- **Structured Data Validation:** Uses Pydantic to validate extracted resume information.
- **Job Description Parsing:** Extracts job titles, required skills, preferred skills, experience, education, and responsibilities.
- **Candidate Matching:** Compares candidate skills against the required skills for a job.
- **Match Percentage:** Calculates a basic skill-coverage percentage for each candidate.
- **JSON Storage:** Saves extracted candidate and job information as JSON files.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Groq API | LLM-powered information extraction |
| Pydantic | Structured output validation |
| PyMuPDF | PDF text extraction |
| python-dotenv | Environment variable management |
| uv | Python package and project management |

## Project Structure

```text
res_parser/
│
├── parsing.py              # Resume parsing
├── read_resume.py          # PDF text extraction
├── parse_job.py            # Job description parsing
├── match_resume.py         # Candidate-job matching
│
├── jobs/
│   └── python_developer.txt
│
├── output/                 # Generated JSON files
├── data/                   # Resume dataset
│
├── .env                    # API key (not committed)
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Aditya-hope/AI-RESUME-SCREENING-AGENT.git
cd AI-RESUME-SCREENING-AGENT
```

### 2. Install dependencies

Install uv if you don't already have it, then run:

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Never commit your API key to GitHub.

### 4. Add resume PDFs

Place your resume dataset in the appropriate directory:

```text
data/data/data/INFORMATION-TECHNOLOGY/
```

### 5. Run the project

Extract candidate information:

```bash
uv run python parsing.py
```

Parse a job description:

```bash
uv run python parse_job.py
```

Match candidates against job requirements:

```bash
uv run python match_resume.py
```

## How It Works

1. PDF resumes are converted into text using PyMuPDF.
2. Resume text is sent to a Groq LLM for structured information extraction.
3. Pydantic validates the extracted candidate information.
4. Job descriptions are processed to extract structured job requirements.
5. Candidate skills are compared against required job skills.
6. A basic match percentage and matched/missing skill report are generated.

## Matching Method

The current matching system calculates required-skill coverage:

**Match Percentage = (Matched Required Skills / Total Required Skills) × 100**

This is a basic rule-based matching approach using text comparison. It does not represent a probability of hiring or a validated measure of candidate quality.

## Future Improvements

- Semantic skill matching using embeddings.
- Better candidate name and information extraction.
- Work experience and project-based matching.
- Preferred skill scoring.
- Candidate ranking and comparison.
- Web dashboard using Flask.
- Explainable matching with supporting resume evidence.

## Responsible Use

This project is intended as an AI engineering learning project and decision-support prototype. Matching scores should not be used as the sole basis for hiring or rejecting candidates. Human review is essential, and sensitive personal attributes should not be used in candidate scoring.

## Author

**Aditya**

GitHub: [Aditya-hope](https://github.com/Aditya-hope)