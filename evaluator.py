from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_ollama import OllamaLLM
import json
import re

# Load embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Load FAISS
db = FAISS.load_local(
    "faiss_db",
    embeddings,
    allow_dangerous_deserialization=True
)

# Use tiny model
llm = OllamaLLM(model="tinyllama")


def clean_json(text):
    text = re.sub(r"```json|```", "", text)
    match = re.search(r"\{.*\}", text, re.DOTALL)
    return match.group() if match else text


def evaluate_answer(question, student_answer, max_marks):
    docs = db.similarity_search(question, k=2)  # reduced k → faster
    context = "\n".join([doc.page_content for doc in docs])

    prompt = f"""
Evaluate answer strictly.

Q: {question}
Max Marks: {max_marks}

Reference:
{context}

Student:
{student_answer}

Return JSON:
{{
 "marks": number,
 "max_marks": {max_marks},
 "justification": "short",
 "missing_points": "short",
 "suggestions": "short"
}}
"""

    response = llm.invoke(prompt)
    cleaned = clean_json(response)

    try:
        return json.loads(cleaned)
    except:
        return {
            "marks": 0,
            "max_marks": max_marks,
            "justification": "Error",
            "missing_points": "Parsing issue",
            "suggestions": "Retry"
        }


def evaluate_multiple(questions, answers):
    results = []

    for i, q in enumerate(questions):
        ans = answers[i] if i < len(answers) else ""

        result = evaluate_answer(q["question"], ans, q["marks"])

        results.append({
            "question": q["question"],
            "marks": q["marks"],
            "evaluation": result
        })

    return results