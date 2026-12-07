from agents.paper_agent import PaperAgent

agent = PaperAgent("sample.pdf")

question = input("Ask a question: ")

answer = agent.answer(question)

print("\nAnswer:\n")

print(answer)