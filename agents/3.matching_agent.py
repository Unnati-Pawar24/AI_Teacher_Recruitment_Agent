def match_candidate(candidate, vacancy):
   candidate_skills = set(candidate.get("skills", []))
   required_skills = set(vacancy.get("skills", []))
   score = 0
   if candidate['subject'].lower() == vacancy['subject'].lower():
    score += 30
    
   if candidate['qualification'].lower() == vacancy['qualification'].lower():
    score += 25

   if vacancy['experience'] > 0:
        experience_score = min(
            candidate['experience'] / vacancy['experience'], 1
        )
        score += experience_score * 15

   if candidate['teach_class'] == vacancy['classes']:
        score += 10
   candidate_skills = set(candidate.get("skills", []))
   required_skills = set(vacancy.get("skills", []))


   if required_skills:
    score += (len(candidate_skills & required_skills)/ len(required_skills)) * 10

    # Job type match: 10 marks
   if candidate["job_type"].lower() == vacancy["job_type"].lower():
    score += 10 
   return round(score, 2)

if __name__ == "__main__":

    candidates = [
        {
            "name": "John Doe",
            "subject": "Mathematics",
            "qualification": "B.Ed",
            "experience": 2,
            "skills": ["communication", "organizational"],
            "job_type": "Full-time",
            "teach_class": "9th to 12th"
        },
        {
            "name": "Jane Smith",
            "subject": "Mathematics",
            "qualification": "B.Ed",
            "experience": 3,
            "skills": ["communication", "organizational"],
            "job_type": "Full-time",
            "teach_class": "5th to 9th"
        },
        {
                    "name": "Richa Alord",
                    "subject": "Mathematics",
                    "qualification": "B.Ed",
                    "experience": 6,
                    "skills": ["communication", "organizational", "problem-solving"],
                    "job_type": "Part-time",
                    "teach_class": "9th to 12th"
                }
    ]

    vacancy = {
        "subject": "Mathematics",
        "qualification": "B.Ed",
        "experience": 3,
        "skills": ["communication", "organizational"],
        "job_type": "Full-time",
        "classes": "9th to 12th"
    }

    result =[]
    for candidate in candidates:
        score = match_candidate(candidate, vacancy)
        result.append((candidate, score))    
    result.sort(key=lambda x: x[1], reverse=True)

    for candidate, score in result:
        print(f"Candidate Name : {candidate['name']}, Score: {score}")

