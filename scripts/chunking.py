import fitz
import re
from langchain_text_splitters  import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer

def return_text(path):
    doc=fitz.open(path)
    all_text=""
    for page in doc:
        all_text+=page.get_text()
        all_text=re.sub(r"\s+"," ",all_text)
    return all_text


text=return_text(r'C:\TurmericGPT\data\raw\turmeric1.pdf')

# chunking
splitter=RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=50
)
chunks=splitter.split_text(text)
# print(len(chunks))
# print(chunks[1])

model=SentenceTransformer('all-MiniLM-L6-v2')
embeddings=model.encode(chunks)

