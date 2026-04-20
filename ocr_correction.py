from langchain_ollama import OllamaLLM

llm = OllamaLLM(model="tinyllama")

def clean_ocr_text(text):
    return text  # No LLM → instant