
from datetime import datetime

company_name = "ABC Technologies Pvt. Ltd."
company_address = "Vadodara, Gujarat, India"

employee = {
    "Employee ID": "EMP1025",
    "Employee Name": "Rahul Sharma",
    "Department": "Software Development",
    "Designation": "Python Developer",
    "Bank Account": "XXXXXX4587",
    "PAN Number": "ABCDE1234F",
    "Pay Month": "May 2026"
}

basic_salary = 50000
hra = 15000
special_allowance = 8000
medical_allowance = 2000
bonus = 5000

gross_salary = (
    basic_salary +
    hra +
    special_allowance +
    medical_allowance +
    bonus
)

pf = 3000
professional_tax = 200
income_tax = 5000

total_deductions = pf + professional_tax + income_tax

net_salary = gross_salary - total_deductions

salary_slip = f"""
========================================================
                 {company_name}
            {company_address}
========================================================

                    SALARY SLIP
                  Pay Month: {employee['Pay Month']}

--------------------------------------------------------
Employee Details
--------------------------------------------------------
Employee ID     : {employee['Employee ID']}
Employee Name   : {employee['Employee Name']}
Department      : {employee['Department']}
Designation     : {employee['Designation']}
Bank Account    : {employee['Bank Account']}
PAN Number      : {employee['PAN Number']}

--------------------------------------------------------
Earnings
--------------------------------------------------------
Basic Salary        : ₹ {basic_salary:,.2f}
HRA                 : ₹ {hra:,.2f}
Special Allowance   : ₹ {special_allowance:,.2f}
Medical Allowance   : ₹ {medical_allowance:,.2f}
Bonus               : ₹ {bonus:,.2f}

Gross Salary        : ₹ {gross_salary:,.2f}

--------------------------------------------------------
Deductions
--------------------------------------------------------
Provident Fund      : ₹ {pf:,.2f}
Professional Tax    : ₹ {professional_tax:,.2f}
Income Tax          : ₹ {income_tax:,.2f}

Total Deductions    : ₹ {total_deductions:,.2f}

--------------------------------------------------------
Net Salary Payable  : ₹ {net_salary:,.2f}
--------------------------------------------------------

Generated On: {datetime.now().strftime("%d-%m-%Y %H:%M:%S")}

Authorized Signature
_____________________
"""

file_name = "salary_slip.txt"

with open(file_name, "w", encoding="utf-8") as file:
    file.write(salary_slip)

print(f"Salary slip generated successfully: {file_name}")