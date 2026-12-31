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

Vacancy_system_prompt = """
You are an expert teacher recruitment agent.
your task is to understand school job vacancies and extract important teacher requirements.

extract the following information from the vacancy description:
1. Subject
2. Required qualification
3. Minimum years of experience
4. Classes to be taught
5. Required skills
6. Job type

rules:
- return only valid json.
- do not invent missing information.
- if information unavailable, return null for that field.
- keep the extracted information clear and accurate.
"""

def understand_vacancy(vacancy_description):
    prompt = f"""
    {Vacancy_system_prompt}
    Here is the school vacancy description:
    {vacancy_description}
    """
    response = llm.invoke(prompt)
    try:
        result = json.loads(response.content)
        return result
    except json.JSONDecodeError:
        print("Error: Invalid JSON response")
        return None

if __name__ == "__main__":
    description = """
    We are looking for a passionate Mathematics teacher to join our team.
    Requirements:
    - Candidate must have B.Ed qualification and be proficient in teaching Mathematics.
    - Minimum of 3 years teaching experience.
    - Ability to teach classes from Grade 9 to Grade 12.    
    - Strong communication and organizational skills.
    Job Type: Full-time.

    """
    result = understand_vacancy(description)
    print(result)
