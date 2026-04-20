import streamlit as st
from evaluator import evaluate_multiple
from grading import grade_from_marks
from file_handler import extract_text_from_pdf, extract_text_from_image
from question_parser import parse_questions
from answer_matcher import match_answers

st.set_page_config(page_title="Fast AI Evaluator", layout="wide")

st.title("⚡ Fast AI Answer Evaluator")

question_paper = st.text_area("📘 Question Paper")

uploaded_file = st.file_uploader("Upload Answer Sheet", type=["pdf", "png", "jpg"])

answers = []

if uploaded_file:
    if uploaded_file.type == "application/pdf":
        text = extract_text_from_pdf(uploaded_file)
    else:
        text = extract_text_from_image(uploaded_file)

    st.text_area("Extracted Text", text)

    questions = parse_questions(question_paper)

    matched = match_answers(questions, text)

    answers = [m.get("answer", "") for m in matched]

# -----------------------------
# Evaluate
# -----------------------------
if st.button("Evaluate"):

    questions = parse_questions(question_paper)
    results = evaluate_multiple(questions, answers)

    total_obtained = 0
    total_marks = 0

    for i, res in enumerate(results):
        eval_data = res["evaluation"]

        st.subheader(f"Q{i+1}")

        st.write(f"Marks: {eval_data['marks']} / {eval_data['max_marks']}")
        st.write(eval_data["justification"])

        total_obtained += eval_data["marks"]
        total_marks += eval_data["max_marks"]

    st.success(f"Total: {total_obtained}/{total_marks}")

    if total_marks > 0:
        grade = grade_from_marks(total_obtained, total_marks)
        st.info(f"Grade: {grade}")