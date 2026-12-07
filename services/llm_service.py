from langchain_ollama import ChatOllama

# Create ONE global LLM instance
_llm = ChatOllama(
    model="llama3.2",
    temperature=0
)


class LLMService:

    def ask(self, context, question):

        prompt = f"""
You are an AI Research Assistant.

Answer ONLY using the information provided in the context.

If the answer is not present, reply exactly:
"I couldn't find that information in the uploaded paper."

Context:
{context}

Question:
{question}

Answer:
"""

        print("=" * 60)
        print("PROMPT LENGTH:", len(prompt))
        print("=" * 60)

        response = _llm.invoke(prompt)

        return response.content