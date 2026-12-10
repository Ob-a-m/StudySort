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
    
    pather = generate_paths(destination_paths)

    for key, value in pather.items():
        destination = pather[value]