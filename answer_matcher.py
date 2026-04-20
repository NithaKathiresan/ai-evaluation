from langchain_ollama import OllamaLLM
import json

llm = OllamaLLM(model="tinyllama")

def match_answers(questions, full_text):
    # Split answers using --- (fast rule-based)
    parts = full_text.split("---")

    answers = []
    for i, q in enumerate(questions):
        ans = parts[i].strip() if i < len(parts) else ""
        answers.append({
            "question": q["question"],
            "answer": ans
        })

    return answers