import os
import datetime
import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
import smtplib
from email.message import EmailMessage

# ---------------------- Paths ----------------------
BASE = os.path.dirname(" change this to your project directory ")  # Change this to your project directory  

        DATA = os.path.join(BASE, "DATA folder path")  # Change this to your DATA folder path   
        OUT = os.path.join(BASE, "change this to your project directory ")
os.makedirs(OUT, exist_ok=True)

# ---------------------- Config ----------------------
sender_email = "    "           # Your Gmail
app_password = "    "       # App Password for Gmail

# ---------------------- Load Employees ----------------------
employees_file = os.path.join(DATA, "employees.xlsx")
employees = pd.read_excel(employees_file)

# ---------------------- Calculate Net Pay and add to Excel ----------------------
employees["NetPay"] = ( 
    employees["Basic"] +
    (employees["Basic"] * employees["HRA_pct"]/100) +
    employees["Allowances"] -
    employees["Other_Deductions"] -
    (employees["Basic"] * 0.12)  # PF deduction
)

# Optional: save updated Excel with NetPay column
employees.to_excel(os.path.join(DATA, "employees_with_netpay.xlsx"), index=False)
month_str = datetime.date.today().strftime("%B %Y")
manifest = []

# ---------------------- Function to send email ----------------------
def send_email(to_email, name, pdf_path, month_str):
    msg = EmailMessage()
    msg["Subject"] = f"Payslip for {month_str}"
    msg["From"] = sender_email
    msg["To"] = to_email

    msg.set_content(f"Dear {name},\n\nPlease find attached your payslip for {month_str}.\n\nRegards,\nHR Department")

    # Attach PDF
    with open(pdf_path, "rb") as f:
        msg.add_attachment(f.read(), maintype="application", subtype="pdf", filename=os.path.basename(pdf_path))

    # Send email via Gmail SMTP
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(sender_email, app_password)
        smtp.send_message(msg)
        print(f"Email sent to {name} ({to_email})")

# ---------------------- Generate Payslips ----------------------
for _, e in employees.iterrows():
    empid = e["EmployeeID"]
    name = e["Name"]
    dept = e.get("Department", "N/A")
    email = e.get("Email")
    basic = float(e["Basic"])
    hra = basic * (float(e.get("HRA_pct", 20)) / 100.0)
    allowances = float(e.get("Allowances", 0))
    pf = basic * 0.12
    other = float(e.get("Other_Deductions", 0))
    gross = basic + hra + allowances
    deductions = pf + other
    net = e["NetPay"]

    # ---------------------- Create PDF ----------------------
    filename = os.path.join(OUT, f"{empid}_{month_str.replace(' ','_')}.pdf")
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4

    # Header
    c.setFont("Helvetica-Bold", 16)
    c.drawString(1 * inch, height - 1 * inch, "Institute Name - Salary Slip")
    c.setFont("Helvetica", 11)
    c.drawString(1 * inch, height - 1.3 * inch, f"Employee: {name} ({empid})")
    c.drawString(1 * inch, height - 1.5 * inch, f"Department: {dept}")
    c.drawString(1 * inch, height - 1.7 * inch, f"Month: {month_str}")

    # Salary Details
    y = height - 2.2 * inch
    line_height = 18
    items = [
        ("Basic Pay", basic),
        ("HRA", hra),
        ("Allowances", allowances),
        ("Gross Pay", gross),
        ("PF (12%)", pf),
        ("Other Deductions", other),
        ("Net Pay", net),
    ]
    for label, value in items:
        c.drawString(1 * inch, y, f"{label}")
        c.drawRightString(6.5 * inch, y, f"₹ {value:,.2f}")
        y -= line_height

    # Footer
    c.setFont("Helvetica-Oblique", 9)
    c.drawString(1 * inch, 0.8 * inch, "This is a system-generated payslip.")
    c.save()

    # ---------------------- Send Email ----------------------
    if pd.notna(email):
        send_email(email, name, filename, month_str)

    # ---------------------- Add to Manifest ----------------------
    manifest.append({
        "EmployeeID": empid,
        "Name": name,
        "Department": dept,
        "NetPay": net,
        "FilePath": filename
    })

# ---------------------- Save Manifest CSV ----------------------
manifest_path = os.path.join(OUT, "..", "payslips_manifest.csv")
pd.DataFrame(manifest).to_csv(manifest_path, index=False)
print(f"Payslips generated and emailed for {len(manifest)} employees.")
print(f"Manifest saved at: {manifest_path}")