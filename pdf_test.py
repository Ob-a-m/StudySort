from pathlib import Path
import pymupdf
#pdf tester
file_path = input("Enter pdf file path: ")

while not Path(file_path).is_file() or not file_path.lower().endswith(".pdf"):
    file_path = input("Inavlid file or file type, try again: ")



doc = pymupdf.open(file_path)

print("Total pages:", doc.page_count)

for i in range(doc.page_count):
    print("Page", i + 1 , ":\n")
    print(doc[i].get_text())

doc.close()