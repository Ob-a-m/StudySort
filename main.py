from pdf_extractor import pdf_extraction
from pathlib import Path

print("Welcome to StudySort!")

#The user inputs direcotory, and assining is to variable directory.
directory = Path(input("Enter folder path: "))

#file count varable
file_count = 0
#Dictionary
suffixes = {"No extension" : 0}
pdf_contents = {}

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
                    pdf_contents[str(p)] = extracted_pdf
                    print("PDF extraction: Succesful\n")

    print("\nTotal files: ", file_count)

    print("\nFile type summary:\n")
               
    for key, value in suffixes.items():
        if key != "No extension":
            print(key + ":", value)
    
    print("No Extensions:",suffixes["No extension"])
                


else:
    print("Invalid path!!")
