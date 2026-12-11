from pdf_extractor import pdf_extraction
file_path = input("enter file path: ")
result = pdf_extraction(file_path)
# this is a pdf extractor test
if result is None:
    print("extraction failed!!")

else:
    print(result)