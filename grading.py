def grade_from_marks(marks, max_marks):
    percentage = (marks / max_marks) * 100

    if percentage >= 85:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 50:
        return "C"
    else:
        return "Fail"