import openpyxl

book = openpyxl.load_workbook("D:\\Praveen\\TestInPython-2.xlsx")

sheet = book.active

cell = sheet.cell(row=1, column=1)

print(cell.value)
sheet['B2'] = "Praveen"
sheet['C2'] = "Kumar"
sheet['D2'] = "pb@gmail.com"

book.save("D:\\Praveen\\TestInPython-2.xlsx")

print(cell.value)
print(sheet.max_row)
print(sheet.max_column)

for r in range(1,sheet.max_row+1):
    print()
    for c in range(1,sheet.max_column+1):
        print(sheet.cell(row=r,column=c).value, end="  ")

