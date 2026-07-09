from pymupdf  import fitz
import re
reader = PdfReader(r"C:\TurmericGPT\data\raw\turmeric1.pdf")
pages=reader.pages
all_text=""
for page in pages:
    text=page.extract_text()
    text=re.sub(r"\s+"," ",text)
    all_text+=text

print(all_text)