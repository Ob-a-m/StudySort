from docx_extractor import docx_extraction

file_path = input("Enter file path: ")

result = docx_extraction(file_path)

if result is None:
    print("Extraction failed")
else:
    print(result)