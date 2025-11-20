import sys
try:
    from pypdf import PdfReader
except ImportError:
    print("pypdf not installed")
    sys.exit(1)

def search_pdf(file_path, keywords):
    try:
        reader = PdfReader(file_path)
        print(f"--- Searching {file_path} for {keywords} ---")
        for i, page in enumerate(reader.pages): 
            text = page.extract_text()
            found = False
            for kw in keywords:
                if kw.lower() in text.lower():
                    found = True
                    break
            
            if found:
                print(f"--- Page {i+1} ---")
                lines = text.split('\n')
                for line in lines:
                    for kw in keywords:
                        if kw.lower() in line.lower():
                            print(f"MATCH: {line}")
                            break
                print("\n")
    except Exception as e:
        print(f"Error reading {file_path}: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python search_pdf.py <pdf_path> <keyword1> [keyword2 ...]")
        sys.exit(1)
    search_pdf(sys.argv[1], sys.argv[2:])
