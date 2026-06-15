from reportlab.platypus import *
from reportlab.lib.styles import getSampleStyleSheet

def generate_pdf(results):

    doc = SimpleDocTemplate("Interview_Report.pdf")

    styles = getSampleStyleSheet()

    story = []

    story.append(
        Paragraph(
            "AI Interview Report",
            styles['Title']
        )
    )

    for item in results:

        story.append(
            Paragraph(item, styles['BodyText'])
        )

        story.append(Spacer(1,10))

    doc.build(story)

    return "Interview_Report.pdf"

