from pathlib import Path

print("Welcome to StudySort!")

directory = Path(input("Enter folder path: "))

file_count = 0

if directory.is_dir():
    print("\nfiles found:")

    for p in directory.iterdir():
        if p.is_file():
            file_count = file_count + 1
            print(p.name)

    print("Total files: ", file_count)
else:
    print("Invalid path!!")