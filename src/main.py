from .agent_a import orchestrate
import os

def run_demo_interactive():
    print("Agentic AI demo. Type 'exit' to quit.")
    use_openai = bool(os.getenv("OPENAI_API_KEY"))
    if use_openai:
        print("[main] OpenAI key detected: LLM summaries enabled.")
    else:
        print("[main] No OpenAI key: using rule-based summarizer.")

    while True:
        req = input("\nEnter user request: ").strip()
        if req.lower() in ("exit", "quit"):
            print("Bye.")
            break
        result = orchestrate(req, use_openai=use_openai)
        print("\n--- Final Output ---")
        print(f"Original request: {result['original_request']}")
        for idx, t in enumerate(result["tasks"], 1):
            print(f"Task {idx}: {t}")
        if result.get("responses"):
            print("\nTask Results (raw):")
            for r in result["responses"]:
                print(f"- {r['task']['type']} -> (snippet) {str(r['result'])[:400]}")

        print("\nSummary:")
        print(result.get("final_summary", "No summary produced."))

def run_demo(text: str):
    """Programmatic entry used in tests or demos."""
    use_openai = bool(os.getenv("OPENAI_API_KEY"))
    return orchestrate(text, use_openai=use_openai)

if __name__ == "__main__":
    run_demo_interactive()
