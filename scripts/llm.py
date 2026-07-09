import google.generativeai as genai
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

genai.configure(api_key="")

model = genai.GenerativeModel("gemini-2.5-flash")

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vector_db = FAISS.load_local(
    "vector_database",
    embedding_model,
    allow_dangerous_deserialization=True
)

retriever = vector_db.as_retriever(
    search_kwargs={"k": 3}
)
while True:

    question = input("\nAsk a question (type 'exit' to quit): ")

    if question.lower() == "exit":
        break


    results = retriever.invoke(question)

    context = "\n\n".join(
        [doc.page_content for doc in results]
    )

    prompt = f"""
    You are an expert in turmeric farming.

    Instructions:
    - Answer only using the provided context.
    - Write the answer in simple English.
    - Combine information from all relevant chunks.
    - Do not copy sentences exactly.
    - If the answer is not available in the context, reply:
    "I don't know based on the provided document."


    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    response = model.generate_content(prompt)

    print(response.text)
