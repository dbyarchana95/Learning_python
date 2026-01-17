from openpyxl import Workbook
wb = Workbook()
ws = wb.active
ws['A1'] = "RCV Academy"

testdata = [['Name','City'],['Manish','Melbourne'],['Rama','Banglore'],['Sam','London']]
for data in testdata:
    ws.append(data)

wb.save("demoexcel.xlsx")


for i in range(1,6):
    for j in range(1,5):
        ws.cell(row=i,column=j).value = i+j
wb.save("demoexcel.xlsx")