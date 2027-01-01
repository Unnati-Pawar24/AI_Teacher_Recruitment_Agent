import os
import json
from dotenv import load_dotenv   
from langchain_groq import ChatGroq     

load_dotenv()
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

Assessment_system_prompt = """
You are an expert teacher assessment question generator
for a teacher recruitment system.

Your task is to generate subject-specific assessment
questions to evaluate a teacher's knowledge.

You will receive the following information:
1. Subject
2. Classes to be taught
3. Difficulty level (Easy, Medium, Hard)
4. Number of questions to generate

RULES:
- Generate questions relevant to the given subject.
- Questions must be appropriate for the specified classes.
- Follow the requested difficulty level.
- Generate exactly the requested number of questions.
- Every question must have exactly four options.
- Each question must have only one correct answer.
- Avoid duplicate or repetitive questions.
- Questions should test conceptual understanding and
  subject knowledge.
- Do not include questions unrelated to the subject.
- Do not invent incorrect or ambiguous answer options.
- Create two sections in the output.
- The first section should contain only the questions and options for the teacher to see.
- The second section should contain the correct answers and explanations for evaluation purposes.
- Never include correct answers or explanations inside assessment_questions.
- Each entry in answer_key must correspond to the correct question number.
- Give short and clear explanations for the correct answers.

OUTPUT FORMAT:
Return only valid JSON.
Do not include Markdown or additional explanations
outside the JSON.

Use this structure:

{
    "assessment_questions": [
        {
            "question": "Question text",
            "options": [
                "Option A",
                "Option B",
                "Option C",
                "Option D"
            ]
        }
    ],
    "answer_key": [
        {
            "question_number": 1,
            "question": "Question text",
            "correct_answer": "Option A",
            "explanation": "Explanation of the correct answer"
        }
    ]
}
"""

def generate_question(subject,classes,difficulty,num_questions):
    prompt = f"""
    {Assessment_system_prompt}
    Subject: {subject}
    Classes to be taught: {classes}
    Difficulty level: {difficulty}
    Number of questions to generate: {num_questions}
    """
    response = llm.invoke(prompt)   
    try:
        result = json.loads(response.content)
        return result
    except json.JSONDecodeError:
        print("Error: Invalid JSON response")
        return None 
    

if __name__ == "__main__":
    subject = "English"
    classes = "8th"
    difficulty = "Medium"
    num_questions = 2

    result = generate_question(subject, classes, difficulty, num_questions)
    print(result)