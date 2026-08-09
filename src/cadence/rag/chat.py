"""
Basic chat interface for Cadence's music theory RAG (Phase 1).

Run interactively: `uv run -m cadence.rag.chat`
"""

from cadence.rag.query import answer


def main() -> None:
    print("Cadence — music theory chat. Ask about scales, chords, or progressions.")
    print("Type 'exit' to quit.\n")
    while True:
        question = input("You: ").strip()
        if question.lower() in {"exit", "quit"}:
            break
        if not question:
            continue
        print(f"Cadence: {answer(question)}\n")


if __name__ == "__main__":
    main()
