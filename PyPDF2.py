# MERGE PDF files :
from PyPDF2 import PdfWriter

merger = PdfWriter()

pdfs = []

n = int(input("How many pdfs you want to merge? \n"))

for i  in range (n):
    file = input(f"Enter {i+1} pdf : ")
    pdfs.append(file)

for pdf in pdfs:
    merger.append(pdf)

merger.write("merged-pdf.pdf")
merger.close()
