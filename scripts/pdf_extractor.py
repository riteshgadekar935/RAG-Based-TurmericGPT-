import fitz
import re
def get_pure_text(file_path):
    doc = fitz.open(file_path)

    all_text = ""

    for page in doc:
        all_text += page.get_text()
        all_text=re.sub(r"\s+"," ",all_text)
    return all_text

text=get_pure_text(r'C:\TurmericGPT\data\raw\turmeric1.pdf')
print(text)
