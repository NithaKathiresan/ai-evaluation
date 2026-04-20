import pytesseract
from PIL import Image
from pypdf import PdfReader
import re

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_text_from_pdf(file):
    reader = PdfReader(file)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    return text


def extract_text_from_image(file):
    image = Image.open(file)
    return pytesseract.image_to_string(image)


def split_answers_by_questions(text):
    # Split using Q1, Q2, Q3 pattern
    pattern = r"(Q\d+[:\.].*?)(?=Q\d+[:\.]|$)"
    matches = re.findall(pattern, text, re.DOTALL | re.IGNORECASE)

    answers = []

    for match in matches:
        # Remove question part
        parts = match.split("\n", 1)
        if len(parts) > 1:
            answers.append(parts[1].strip())
        else:
            answers.append(match.strip())

    return answers
