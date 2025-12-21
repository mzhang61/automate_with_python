import openpyxl
from openpyxl.utils import get_column_letter, column_index_from_string


wb = openpyxl.load_workbook("example.xlsx")
print(wb.sheetnames)

sheet = wb["Sheet1"]
print(sheet["B1"].value)
print(sheet["C1"].value)
# row and column start on 1 not 0
print(sheet.cell(row=1, column=3).value )
# print out max row and column
print(sheet.max_row)
print(sheet.max_column)

print(get_column_letter(27))
print(column_index_from_string("M"))

# print table content from A1 to C3
for row in sheet["A1": "C3"]:
    for cell in row:
        print(cell.coordinate, cell.value)
    print("---")

# remember to save after editing the excel
wb = openpyxl.Workbook()
sheet1 = wb.active
sheet1["A1"] = "Hello, world!"
wb.save("out.xlsx")

# create and delete sheet
wb.create_sheet(title="NewSheet")
del wb["NewSheet"]
wb.save("out.xlsx")