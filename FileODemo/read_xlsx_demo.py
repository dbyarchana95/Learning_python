from openpyxl import Workbook, load_workbook
wb = load_workbook(filename = 'demoexcel.xlsx')
sh = wb['DemoSheet']

row_ct = sh.max_row
col_ct = sh.max_column

print(row_ct)
print(col_ct)

print(sh['A3'].value)

print(wb['DemoSheet']['A2'].value)
print(sh.cell(row=2,column=2).value)

for i in range (1,row_ct+1):
    for j in range (1, col_ct+1):
        print(sh.cell(row=i,column=j).value, end=' ')
    print('\n')