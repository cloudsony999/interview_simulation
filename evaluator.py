from gemini_service import ask_gemini
import json

def evaluate_answer(question, answer):

    prompt = f"""
    Question:
    {question}

    Answer:
    {answer}

    Evaluate answer.

    Return JSON:

    {{
      "score":8,
      "feedback":"Good answer"
    }}
    """

    response = ask_gemini(prompt)

    try:
        result = json.loads(response)

        return result

    except:

        return {
            "score":5,
            "feedback":"Unable to evaluate"
        }
    