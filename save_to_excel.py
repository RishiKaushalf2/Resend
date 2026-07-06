from openpyxl import Workbook, load_workbook
import os
FILE_NAME = "users.xlsx"

def save_to_excel(name, email):
    if os.path.exists(FILE_NAME):
        workbook = load_workbook(FILE_NAME)
        sheet = workbook.active
    else:
        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "Users"
        sheet.append(["Name", "Email"])

    sheet.append([name, email])

    workbook.save(FILE_NAME)