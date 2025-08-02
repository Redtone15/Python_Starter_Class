from openpyxl import load_workbook
from docx import Document
doc = Document()
doc.add_heading('AP Score Report', level=1)
doc.add_paragraph('Student Name: Bill Gates')
doc.add_paragraph('AP Subject: Calculus BC')
doc.add_paragraph('Score: 5')
doc.add_paragraph('AP Subject: Computer Science A')
doc.add_paragraph('Score: 5')
doc.save('Bill Gates.docx')

#Task2
from openpyxl import Workbook
wb = Workbook()
ws = wb.active
ws.title = "Scores"
ws.append(["Student Name", "Calculus BC", "Computer Science A"])
ws.append(["Bill Gates", 5, 5])
ws.append(["Donald Trump", 4, 5])
ws.append(["George Bush", 3, 1])
ws.append(["Jimmy Gao", 0, 2])
wb.save("AP_scores.xlsx")
#Task3
wb = load_workbook('AP_scores.xlsx')
ws = wb.active
subjects = list(ws.iter_rows(min_row=1, max_row=1, values_only=True))[0][1:]
for row in ws.iter_rows(min_row=2, values_only=True):
    name = row[0]
    scores = row[1:]
    doc = Document()
    doc.add_heading('AP Score Report', level=1)
    doc.add_paragraph(f'Student Name: {name}')
    for subject, score in zip(subjects, scores):
        doc.add_paragraph(f'AP Subject: {subject}')
        doc.add_paragraph(f'Score: {score}')
    filename = f"{name}.docx"
    doc.save(filename)
