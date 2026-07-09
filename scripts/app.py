import streamlit as st
from retriver2 import retriever
from llm2 import llm
st.title('🌱TurmericGPT🌱')

st.write("Ask any question about turmeric.")

question=st.text_input('Enter your query')



if st.button('Ask'):
    results=retriever.invoke(question)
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
     Reply in the SAME LANGUAGE as the user's question.
    - If the user asks in English, answer in English.
    - If the user asks in Hindi, answer in Hindi.
    - If the user asks in Marathi, answer in Marathi.
    - If the answer is not available in the context, reply:
    "this is not about turmeric only ask about turmeric."

        Context:
        {context}

        Question:
        {question}

        Answer:
        """
    with st.spinner("thinking....."):
        response = llm.invoke(prompt)
    st.write(response.content)