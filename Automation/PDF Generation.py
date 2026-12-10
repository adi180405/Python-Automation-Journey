from fpdf import FPDF
import time
today_date=input("today date")
offer_letter_no=input("offer letter no")

pdf=FPDF(orientation='P',unit='pt',format='A4')
pdf.add_page()
pdf.image(r"C:\Python-Automation-Journey\Automation\Drevox_ Innovate, Automate, Grow.png",w=0,h=60,x=500)
pdf.set_font(family="Times",style='B',size=16)
pdf.cell(w=0,h=50,text="Offer Letter",align='C',new_x="LMARGIN", new_y="NEXT")
pdf.set_font("Times", size=12,style='B')

pdf.cell(w=180, h=10, text=f"Date: {today_date}", new_x="LMARGIN", new_y="NEXT")

pdf.cell(w=180, h=10, text=f"Offer Letter No: {offer_letter_no}", new_x="LMARGIN", new_y="NEXT")
pdf.output("outpuit.pdf")