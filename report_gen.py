import io
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas


def generate_pdf_report(scan_data: dict) -> io.BytesIO:
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter

    y = height - 50
    c.setFont("Helvetica-Bold", 18)
    c.drawString(50, y, "CyberGuard - Website Security Report")
    y -= 30

    c.setFont("Helvetica", 11)
    c.drawString(50, y, f"Target URL: {scan_data['target_url']}")
    y -= 18
    c.drawString(50, y, f"Scan Date: {scan_data['scan_date']}")
    y -= 18
    c.drawString(50, y, f"Overall Security Score: {scan_data['overall_score']} / 100")
    y -= 30

    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "Findings & Remediation")
    y -= 25

    for item in scan_data["findings"]:
        if y < 100:
            c.showPage()
            y = height - 50

        c.setFont("Helvetica-Bold", 11)
        c.drawString(50, y, f"[{item['severity'].upper()}] {item['check']}")
        y -= 16

        c.setFont("Helvetica", 10)
        c.drawString(60, y, f"Details: {item['description'][:95]}")
        y -= 14
        c.drawString(60, y, f"Remediation: {item['remediation'][:95]}")
        y -= 24

    c.save()
    buffer.seek(0)
    return buffer