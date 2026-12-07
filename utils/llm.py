from langchain_ollama import ChatOllama
llm = ChatOllama(
    model="llama3.2",
    temperature=0
)
def ask_llm(context, question):
    """
    Ask Llama 3.2 using retrieved context.
    """
    prompt = f"""
You are an AI Research Assistant.

Answer ONLY using the information given in the context.

If the answer is not present, reply:

"I couldn't find that information in the uploaded paper."

Context:
{context}

Question:
{question}

Answer:
"""
    try:
        response = llm.invoke(prompt)
        return response.content
    except Exception as e:
        return f"LLM Error: {str(e)}"