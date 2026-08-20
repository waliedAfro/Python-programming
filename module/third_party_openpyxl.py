
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl import Workbook ,load_workbook 

"""
Working with openpyxl
openpyxl is the industry standard for interacting with Microsoft Excel 
.xlsx files without needing Excel installed.
"""

# pip install openpyxl

# Creating a New Excel File


# Create a new workbook and select active sheet
wb = Workbook()          #Workbook
ws = wb.active           #WorkSheet
ws.title = "Sales Report"

# Add headers
ws.append(["Item", "Price", "Quantity", "Total"])

# Add data rows
data = [
    ["Laptop", 1200, 2],
    ["Monitor", 300, 4],
    ["Mouse", 25, 10]
]

for row in data:
    row.append(row[1]*row[2])
    ws.append(row)

# Save workbook
wb.save("sales_data.xlsx")


# Reading Existing Excel Files
# Load workbook and sheet
wb =  load_workbook("sales_data.xlsx")
ws = wb["Sales Report"]

# Read specific cell
print("Cell A2:", ws["A2"].value)  # Output: Laptop

# Iterate through rows
for row in ws.iter_rows(values_only=True):
    print(row)

wb.close()

# Adding Excel Formulas & Calculations
wb = load_workbook("sales_data.xlsx")
ws = wb["Sales Report"]

# Insert formula to calculate Total for each row
for row in range(2, 5):
    ws[f"D{row}"] = f"=B{row}*C{row}"

# Add a SUM row at the bottom
ws["C5"] = "Grand Total"
ws["D5"] = "=SUM(D2:D4)"

wb.save("sales_data_calculated.xlsx")
wb.close


# Formatting Cells (Fonts, Colors, Alignment)
wb = load_workbook("sales_data_calculated.xlsx")
ws = wb["Sales Report"]

# Define styles
header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
header_fill = PatternFill(start_color="1F497D", end_color="1F497D", fill_type="solid")
center_align = Alignment(horizontal="center", vertical="center")

# Apply styles to the header row (Row 1)
for cell in ws[1]:
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = center_align

wb.save("sales_data_styled.xlsx")
wb.close()
