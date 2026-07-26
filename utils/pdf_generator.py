from datetime import datetime

from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer
from reportlab.platypus import Table, TableStyle
from reportlab.lib import colors

def generate_pdf(summary, ai_summary="", filename="InsightFlow_Report.pdf"):

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    title = styles["Title"]
    title.alignment = TA_CENTER

    heading = styles["Heading2"]
    normal = styles["BodyText"]

    story = []

    story.append(Paragraph("InsightFlow Copilot", title))
    story.append(Paragraph("Executive Business Report", heading))
    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            f"<b>Generated:</b> {datetime.now().strftime('%d %B %Y, %I:%M %p')}",
            normal,
        )
    )

    story.append(Spacer(1, 20))

    story.append(Paragraph("<b>Dataset Overview</b>", heading))
    story.append(Spacer(1, 10))

    table_data = [
        ["Metric", "Value"],
        ["Rows", summary["Rows"]],
        ["Columns", summary["Columns"]],
        ["Missing Values", summary["Missing Values"]],
        ["Duplicate Rows", summary["Duplicate Rows"]],
        ["Memory Usage", f"{summary['Memory Usage (MB)']} MB"],
    ]

    table = Table(table_data, colWidths=[180, 180])

    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2563EB")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),

            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),

            ("BOTTOMPADDING", (0, 0), (-1, 0), 10),

            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),

            ("BACKGROUND", (0, 1), (-1, -1), colors.whitesmoke),

            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ])
    )

    story.append(table)

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            "<b>Generated using InsightFlow Copilot</b>",
            normal,
        )
    )

    story.append(Spacer(1, 20))

    story.append(Paragraph("<b>AI Executive Summary</b>", heading))
    story.append(Spacer(1, 10))

    ai_summary = ai_summary or "AI Insights have not been generated yet."

    for line in ai_summary.split("\n"):

        line = line.strip()

        if not line:
            continue

        # Headings
        if line.startswith("#"):
            heading_text = line.lstrip("#").strip()
            story.append(Paragraph(f"<b>{heading_text}</b>", heading))
            story.append(Spacer(1, 6))

        # Bullet points
        elif line.startswith("*"):
            bullet = line.lstrip("*").strip()
            story.append(Paragraph(f"• {bullet}", normal))

        # Normal text
        else:
            story.append(Paragraph(line, normal))

    story.append(Spacer(1, 10))
            
    doc.build(story)

    return filename