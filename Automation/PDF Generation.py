
from fpdf import FPDF


today_date = input("Enter today's date: ")
offer_letter_no = input("Enter offer letter number: ")
candidate_name = input("Enter candidate name: ")
job_title = input("Enter job title: ")
join_date = input("Enter joining date: ")
salary_amount = input("Enter salary amount: ")

pdf = FPDF(orientation="P", unit="mm", format="A4")
pdf.set_margins(20, 20, 20)
pdf.add_page()
pdf.image(
    r"C:\Python-Automation-Journey\Automation\Drevox_ Innovate, Automate, Grow.png",
    x=155,
    y=10,
    w=35
)
pdf.set_y(40)
pdf.set_font("Times", "B", 22)
pdf.cell(
    w=0,
    h=15,
    text="OFFER LETTER",
    align="C",
    new_x="LMARGIN",
    new_y="NEXT"
)

pdf.ln(15)

pdf.set_font("Times", "", 12)

pdf.cell(
    w=0,
    h=8,
    text=f"Date: {today_date}",
    new_x="LMARGIN",
    new_y="NEXT"
)

pdf.cell(
    w=0,
    h=8,
    text=f"Offer Letter No: {offer_letter_no}",
    new_x="LMARGIN",
    new_y="NEXT"
)

pdf.ln(10)
pdf.set_font("Times", "B", 12)
pdf.cell(
    w=0,
    h=8,
    text=f"Dear {candidate_name},",
    new_x="LMARGIN",
    new_y="NEXT"
)

pdf.ln(5)
pdf.set_font("Times", "", 12)

pdf.multi_cell(
    w=0,
    h=7,
    text=f"""We are pleased to offer you the position of {job_title} at Drevox. After reviewing your qualifications, skills, and experience, we believe you would be a valuable addition to our team.

Your employment will begin on {join_date}. You will be responsible for performing your assigned duties, contributing to team projects, meeting project deadlines, and following company policies.

Your salary will be {salary_amount} per month, subject to the terms and conditions of your employment.

We look forward to having you as part of Drevox and wish you success in your professional journey with us.

Congratulations on your selection!"""
)
pdf.ln(15)
pdf.set_font("Times", "B", 12)
pdf.cell(0, 8, "Sincerely,", new_x="LMARGIN", new_y="NEXT")


pdf.image(
    r"C:\Python-Automation-Journey\Automation\Blue Ink Signature Flourish.png",
    x=12,
    y=pdf.get_y(),
    w=55
)
pdf.ln(15)
pdf.set_font("Times", "", 12)
pdf.cell(0, 8, "Authorized Signatory", new_x="LMARGIN", new_y="NEXT")
pdf.cell(0, 8, "Drevox", new_x="LMARGIN", new_y="NEXT")
pdf.output("Offer_Letter.pdf")

print("Offer Letter generated successfully!")
