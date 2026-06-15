from gemini_service import ask_gemini

def generate_questions(resume_text):

    prompt = f"""
    Candidate Resume:

    {resume_text}

    Generate exactly 5 technical interview questions.

    Return only questions.
    """

    response = ask_gemini(prompt)

    questions = response.split("\n")

    questions = [q.strip() for q in questions if q.strip()]

    return questions[:5]