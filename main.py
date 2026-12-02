from pathlib import Path

print("Welcome to StudySort!")

#The user inputs direcotory, and assining is to variable directory.
directory = Path(input("Enter folder path: "))

#file count varable
file_count = 0


#if statement to check if user inputs a directory (not a file path)
if directory.is_dir():
    print("\nfiles found:")

    #itterates over all files and folders in the given directory
    for p in directory.iterdir():

        #makes sure to count and print only file names in directory
        if p.is_file():
            file_count = file_count + 1
            print(p.name)

    print("Total files: ", file_count)
    
else:
    print("Invalid path!!")