import ollama

MODEL = "llama3.2:3b"  # a free model that runs locally with Ollama


def ask_llm(prompt):
    """Send one prompt to the local model and return its answer as text."""
    response = ollama.chat(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        options={"temperature": 0},  # same question, same answer
    )
    return response.message.content


if __name__ == "__main__":
    print(ask_llm("In one sentence, what is a PDF file?"))
