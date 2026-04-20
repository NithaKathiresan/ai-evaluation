from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def generate_pdf(filename, question, answer, evaluation):
    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()

    content = []

    content.append(Paragraph("<b>AI Answer Evaluation Report</b>", styles['Title']))
    content.append(Spacer(1, 20))

    content.append(Paragraph("<b>Question:</b>", styles['Heading2']))
    content.append(Paragraph(question, styles['Normal']))
    content.append(Spacer(1, 10))

    content.append(Paragraph("<b>Student Answer:</b>", styles['Heading2']))
    content.append(Paragraph(answer, styles['Normal']))
    content.append(Spacer(1, 10))

    content.append(Paragraph("<b>Evaluation:</b>", styles['Heading2']))
    content.append(Paragraph(evaluation, styles['Normal']))

    doc.build(content)
