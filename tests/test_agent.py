from agents.paper_agent import PaperAgent

agent = PaperAgent("sample.pdf")

question = "What dataset was used?"

results = agent.retrieve(question)

print()

print("Retrieved Chunks")

print()

for i, chunk in enumerate(results):

    print("=" * 60)

    print(f"Chunk {i+1}")

    print("=" * 60)

    print(chunk)

    print()