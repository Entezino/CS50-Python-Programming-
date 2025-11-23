from fpdf import FPDF

def main():
    name = input("Name: ")
    create_shirtificate(name)


def create_shirtificate(name):
    pdf = FPDF(orientation="P", unit="mm", format="A4")
    pdf.add_page()

    pdf.set_font("Helvetica", "B", 32)
    pdf.cell(0, 20, "CS50 Shirtificate", ln=True, align="C")

    pdf.image("shirtificate.png", x=10, y=60, w=190)

    pdf.set_font("Helvetica", "B", 24)
    pdf.set_text_color(255, 255, 255)  # white text
    pdf.set_xy(0, 140)
    pdf.cell(0, 10, f"{name} took CS50", align="C")

    pdf.output("shirtificate.pdf")


if __name__ == "__main__":
    main()
