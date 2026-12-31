import os
import json
from dotenv import load_dotenv   # type: ignore[import-not-found]
from langchain_groq import ChatGroq      # type: ignore[import-not-found]

# Load environment variables from .env
load_dotenv()

# Initialize Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

eligibility_system_prompt = """
You are a teacher recruitment eligibility checker.

Compare the candidate profile with the vacancy requirements.

Check:
1. Subject match
2. Required qualification
3. Minimum years of experience
4. Required skills
5. Preferred job type
6. check if candidate can taught the classes mentioned in the vacancy.

Rules:
- Qualification and minimum experience are mandatory.
- Subject must match the vacancy.
- Skills should be compared carefully.
- Job type mismatch should be marked for review.
- Do not invent missing information.
- Return only valid JSON.

Return this structure:
{
    "candidate_name": "",
    "eligible": true,
    "reason": "",
    "checks": {
        "subject_match": true,
        "qualification_match": true,
        "experience_match": true,
        "skills_match": true,
        "job_type_match": true
        "classes_match": true
    }
"""
def check_eligibility(candidate_profile, vacancy_requirements):
    prompt = f"""
    {eligibility_system_prompt}
    Candidate Profile:
    {candidate_profile}
    Vacancy Requirements:
    {vacancy_requirements}
    """
    response = llm.invoke(prompt)
    try:
        result = json.loads(response.content)
        return result
    except json.JSONDecodeError:
        print("Error: Invalid JSON response")
        return None

 

if __name__ == "__main__":
    candidate_profile = """
    Candidate Name: John Doe
        Candidate Qualification: B.Ed in Mathematics
        Candidate Years of Experience: 4 years
        can teach classes from Grade 2 to 12 Grade 
        Candidate Skills: Strong communication, organizational skills, proficiency in teaching Mathematics
        Candidate Preferred Job Type: Full-time
        """
    vacancy_requirements = """
        Subject: Mathematics
        Required Qualification: B.Ed
        Minimum Years of Experience: 3 years
        Classes to be taught: Grade 9 to Grade 12
        Required Skills: Strong communication and organizational skills
        Job Type: Full-time
        """
    result = check_eligibility(candidate_profile, vacancy_requirements)
    print(result)
