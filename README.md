# Payslip Auto Generator

## 📌 Overview

The Payslip Auto Generator is a Python-based automation project that streamlines the payroll process by reading employee information from an Excel file, calculating salaries, generating professional PDF payslips, emailing them to employees, and creating a payslip manifest for record-keeping.

This project eliminates manual payroll processing, reduces errors, and improves efficiency through automation.

---

## 🚀 Features

- Read employee details from an Excel spreadsheet
- Automatically calculate:
  - Basic Pay
  - House Rent Allowance (HRA)
  - Allowances
  - Provident Fund (PF)
  - Other Deductions
  - Net Salary
- Generate individual PDF payslips
- Email payslips automatically to employees
- Create a payslips manifest (CSV) for tracking
- Professional salary slip layout using ReportLab

---

## 🛠️ Technologies Used

- Python
- Pandas
- ReportLab
- OpenPyXL
- SMTP (Email Automation)
- Excel
- CSV

---

## 📂 Project Structure

```
Payslip_Auto_Generator/
│
├── payslip_generator.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── data/
│   └── employees_sample.xlsx
│
├── output/
│   ├── Sample_Payslip.pdf
│   └── payslips_manifest.csv
│
└── assets/
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/payslip-auto-generator.git
```

### 2. Navigate to the project

```bash
cd payslip-auto-generator
```

### 3. Install the required packages

```bash
pip install -r requirements.txt
```

### 4. Update Configuration

Configure your email credentials and update the required file paths in the Python script.

> **Note:** Never commit your personal email credentials or passwords to GitHub.

### 5. Run the project

```bash
python payslip_generator.py
```

---

## 📄 Input

The project accepts employee information from an Excel file containing fields such as:

- Employee ID
- Name
- Department
- Email
- Basic Salary
- HRA Percentage
- Allowances
- Other Deductions

---

## 📑 Output

The application generates:

- Individual PDF payslips
- Payslip manifest (CSV)
- Automatic email delivery of payslips

---

## 📷 Sample Output

The repository includes:

- Sample Employee Excel file
- Sample Generated PDF Payslip
- Sample Payslip Manifest

---

## 🔒 Security Note

For security reasons, email addresses, app passwords, and other sensitive credentials should not be hardcoded in the source code. Use environment variables or configuration files instead.

---

## 🎯 Future Enhancements

- Employee login portal
- Web-based dashboard using Flask
- Password-protected PDF payslips
- Bulk payroll processing
- Database integration
- Payroll analytics dashboard

---

## 👩‍💻 Author

**Jahnavi Rameshbabu**

B.Tech – Artificial Intelligence & Data Science

---

## 📄 License

This project is intended for educational and portfolio purposes.
