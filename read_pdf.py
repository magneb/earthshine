import sys
try:
    from pypdf import PdfReader
except ImportError:
    print("pypdf not installed")
    sys.exit(1)

def read_pdf(file_path):
    try:
        reader = PdfReader(file_path)
        print(f"--- Reading {file_path} ---")
        # Search all pages
        for i, page in enumerate(reader.pages): 
            text = page.extract_text()
            if "mask" in text.lower():
                print(f"--- Found 'mask' on Page {i+1} ---")
                # Print lines containing "mask" and the next line
                lines = text.split('\n')
                for j, line in enumerate(lines):
                    if "mask" in line.lower():
                        print(f"MATCH: {line}")
                        if j + 1 < len(lines):
                            print(f"NEXT:  {lines[j+1]}")
                print("\n")
    except Exception as e:
        print(f"Error reading {file_path}: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python read_pdf.py <pdf_path>")
        sys.exit(1)
    read_pdf(sys.argv[1])
