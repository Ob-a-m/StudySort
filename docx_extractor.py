from pathlib import Path
from docx import Document
from docx.opc.exceptions import PackageNotFoundError

def docx_extraction(file_pat):
    
    file_path = Path(file_pat.strip('"'))
    

    if not file_path.is_file() or file_path.suffix.lower() != ".docx":
        return None
    
    doc_content = ""

    try:
        doc = Document(file_path)
        
        para = doc.paragraphs

        for i in range(len(para)):
            p_text = para[i]
            doc_content += p_text.text + "\n"
        
    except PackageNotFoundError:
        return None
    
    except PermissionError:
        print("You dont have permission!")
        return None
    
    except Exception as e:
        print("Unkown error:", e)
        return None

    
    return doc_content