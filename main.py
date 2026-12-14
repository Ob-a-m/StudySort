from pdf_extractor import pdf_extraction
from pathlib import Path
from docx_extractor import docx_extraction
from classifier import classify_document

print("Welcome to StudySort!")

#The user inputs direcotory, and assining it to variable directory.
directory = Path(input("Enter folder path: "))

#file count varable
file_count = 0
#Dictionary
suffixes = {"No extension" : 0}
file_contents = {}


#if statement to check if user inputs a directory (not a file path)
if directory.is_dir():
    print("\nfiles found:\n")

    #itterates over all files and folders in the given directory
    for p in directory.iterdir():

        #makes sure to count and print only file names in directory
        if p.is_file():

            file_count = file_count + 1
            print(p.name)

            extension = p.suffix.lstrip('.').upper()


            if p.suffix:

                if extension in suffixes:
                    suffixes[extension] += 1
                            
                else:
                    suffixes[extension] = 1
            else:
                
                suffixes["No extension"] += 1

            if extension == "PDF":
                extracted_pdf = pdf_extraction(str(p))
                if extracted_pdf is None:
                    print ("PDF extraction: Failed\n")
                else:
                    file_contents[str(p)] = extracted_pdf
                    print("PDF extraction: Succesful\n")
            elif extension == "DOCX":
                extracted_doc = docx_extraction(str(p))
                if extracted_doc is None:
                    print ("DOCX extraction: Failed\n")
                else:
                    file_contents[str(p)] = extracted_doc
                    print("DOCX extraction: Succesful\n")

           # classify_document(file_contents.items())
    
            



    print("\nTotal files: ", file_count)

    print("\nFile type summary:\n")
               
    for key, value in suffixes.items():
        if key != "No extension":
            print(key + ":", value)
    
    print("No Extensions:",suffixes["No extension"])

    classified_docs = {}
    for key, value in file_contents.items():
       detector = classify_document(value)
       classified_docs[key] = detector

    print("\nClassification summary:")
    for key, value in classified_docs.items():
        print(Path(key).name + " is :", value)
        
else:
    print("Invalid path!!")
