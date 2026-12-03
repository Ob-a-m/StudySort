from pathlib import Path
import pymupdf

def pdf_extraction(file_pat):

    file_path = Path(file_pat.strip('"'))
    if not file_path.is_file() or  file_path.suffix.lower() != ".pdf":
        return None

    page_content = ""

    try:
        doc = pymupdf.open(file_path)

        if doc.is_pdf:

            print("Total pages:", doc.page_count)


            for i in range(doc.page_count):
                pnum = i + 1
                page_content += "Page " + str(pnum) + "\n" + doc[i].get_text()
        else:
            print("File not a pdf!")
            return None

    except pymupdf.FileNotFoundError:
        print("File not found!")
        return None
    except pymupdf.FileDataError as e:
        print("File data not readable: ", e)
        return None
    except Exception as e:
        print("An unknown error occurred: ", e)
        return None
    
    finally:
        if 'doc' in locals() and not doc.is_closed:
            doc.close()

    return page_content