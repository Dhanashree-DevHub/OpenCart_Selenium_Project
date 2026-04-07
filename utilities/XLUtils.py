from openpyxl import load_workbook

def getRowCount(file, sheet):
    wb = load_workbook(file)
    ws = wb[sheet]  #ws = worksheet
    return ws.max_row

def getColumnCount(file, sheet):
    wb = load_workbook(file)
    ws = wb[sheet]
    return ws.max_column

def readData(file, sheet,  row, column):
    wb = load_workbook(file)
    ws = wb[sheet]
    return  ws.cell(row=row, column=column).value

def writeData(file, sheet, row, column, data):
    wb = load_workbook(file)
    ws = wb[sheet]
    ws.cell(row=row, column=column).value = data
    wb.save(file)