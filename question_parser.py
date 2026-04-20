import re

def parse_questions(question_text):
    pattern = r"(Q\d+.*?\((\d+)\s*marks?\))"
    matches = re.findall(pattern, question_text, re.IGNORECASE | re.DOTALL)

    questions = []

    for match in matches:
        full_text = match[0]
        marks = int(match[1])

        # Clean question text
        question = re.sub(r"\(\d+\s*marks?\)", "", full_text).strip()

        questions.append({
            "question": question,
            "marks": marks
        })

    return questions
