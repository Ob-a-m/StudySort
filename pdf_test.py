from pathlib import Path
import pymupdf
#pdf tester

file_path = input("Enter pdf file path: ")

while not Path(file_path).is_file() or not file_path.lower().endswith(".pdf"):
    file_path = input("Inavlid file or file type, try again: ")


try:
    doc = pymupdf.open(file_path)


    if doc.is_pdf:
        print("Total pages:", doc.page_count)

        for i in range(doc.page_count):
            print("Page", i + 1 , ":\n")
            print(doc[i].get_text())
    else:
        print("file not a pdf!")

except pymupdf.FileNotFoundError:
    print("File does not exist!")
except pymupdf.FileDataError as e:
    print("Document unreadable:", e)
except Exception as e:
    print("An unkown error occured:", e)

finally:
    if 'doc' in locals() and not doc.is_closed:
        doc.close()
