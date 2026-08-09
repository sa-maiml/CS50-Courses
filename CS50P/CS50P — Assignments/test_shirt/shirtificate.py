from fpdf import FPDF


class Shirtificate:
    def __init__(self, name):
        self.pdf = FPDF(orientation="P", unit="mm", format="A4")
        self.pdf.add_page()

        self.pdf.set_auto_page_break(auto=False)
        self.name = name

        self.add_header()
        self.add_shirt()

    def add_header(self):
        self.pdf.set_font("Helvetica", "B", 45)
        self.pdf.cell(w=0, h=60, txt="CS50 Shirtificate", align="C", ln=1)

    def add_shirt(self):
        shirt_width = 170
        x_pos = (210 - shirt_width) / 2
        y_pos = 80

        self.pdf.image("shirtificate.png", x=x_pos, y=y_pos, w=shirt_width)

        self.pdf.set_font("Helvetica", "B", 24)
        self.pdf.set_text_color(255, 255, 255)

        self.pdf.set_y(y_pos + 60)
        self.pdf.cell(w=0, h=10, txt=f"{self.name} took CS50", align="C")

    def save(self, filename="shirtificate.pdf"):
        self.pdf.output(filename)


def main():
    name = input("Name: ").strip()
    shirt = Shirtificate(name)
    shirt.save()


if __name__ == "__main__":
    main()
