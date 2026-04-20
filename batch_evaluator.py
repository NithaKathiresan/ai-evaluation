from evaluator import evaluate_multiple

def evaluate_batch(questions, students_answers):
    results = []

    for i, answers in enumerate(students_answers):
        res = evaluate_multiple(questions, answers)

        total = sum(r["evaluation"]["marks"] for r in res)

        results.append({
            "student_id": i+1,
            "total": total,
            "details": res
        })

    return results
