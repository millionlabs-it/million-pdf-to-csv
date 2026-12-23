from reportlab.pdfgen import canvas

def create_demo(path):
    pdf = canvas.Canvas(str(path))
    pdf.drawString(50, 780, "MILLION LABS - Synthetic Demo Quote")

    lines = [
        "A101 | Monitor | 149.00 EUR",
        "A102 | Keyboard | 25.00 EUR",
        "A103 | Mouse | 15.00 EUR"
    ]

    for i, line in enumerate(lines):
        pdf.drawString(50, 730 - i * 30, line)

    pdf.save()

if __name__ == "__main__":
    create_demo("sample_quote.pdf")
    print("PDF dimostrativo creato")
