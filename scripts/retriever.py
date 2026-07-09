from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings


embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vector_db=FAISS.load_local(

    'Vector_database',
    embedding_model,
    allow_dangerous_deserialization=True
)

retriever = vector_db.as_retriever(
    search_type="similarity_score_threshold",
    search_kwargs={
        "score_threshold": 0.5,
        "k": 3
    }
)
question=input('Ask your question about turmeric')
result=retriever.invoke(question)

for i, doc in enumerate(result, start=1):

    print(f"Chunk {i}")
    print(doc.page_content)