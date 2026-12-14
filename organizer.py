from pathlib import Path

def generate_paths(classified_docs):

    destination_paths = {}

    for key, value in classified_docs.items():
        path = Path(key)
        doc_name = path.name
        doc_parent = path.parent

        if value == "Nothing.":
            destination = doc_parent / "Unclassified" / doc_name
        
        elif  value == "Ambigous":
            destination = doc_parent / "Ambiguous" / doc_name
        
        else:
            destination = doc_parent / value / doc_name

        destination_paths[path] = destination

    return destination_paths


def create_folders(destination_paths):
    
    pather = destination_paths.values()

    for value in pather:
        value.parent.mkdir(parents = True, exist_ok = True)

def preview_changes(destination_paths):
    pather = destination_paths.items()

    print("Study sort preview:\n")
    for key,value in pather:
        print("File:", key.name)
        print("Current folder:", key.parent.name)
        print("destination:", value.parent.name)
        print()

    print("Total files:", len(destination_paths))
    print("No files have been moved!")
        

if __name__ == "__main__":
    class_docs = {
        r"C:\Users\obaid\OneDrive\Desktop\StudySort_V2\lab\scans\mixed.pdf": "Ambigous",
        r"C:\Users\obaid\OneDrive\Desktop\StudySort_V2\lab\scans\packet scan.pdf": "Computer_Networks",
        r"C:\Users\obaid\OneDrive\Desktop\StudySort_V2\lab\scans\sideways.pdf": "Operating_Systems"
    }


    fix = generate_paths(class_docs)
    preview_changes(fix)
   
    fold = create_folders(fix)
    