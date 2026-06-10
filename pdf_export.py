from reportlab.platypus import *

from reportlab.lib import colors

from reportlab.lib.styles import getSampleStyleSheet

def generate_pdf(data, filename):

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    content = []

    title = Paragraph(
        "Bridge Inspection Report",
        styles["Title"]
    )

    content.append(title)
    content.append(Spacer(1,20))

    for key,value in data.items():

        text = Paragraph(
            f"<b>{key}</b>: {value}",
            styles["Normal"]
        )

        content.append(text)

    doc.build(content)