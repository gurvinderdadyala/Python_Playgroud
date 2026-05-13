import os
import openai

openai.api_key = os.getenv("OPENAI_API_KEY")

if openai.api_key is None:
    raise ValueError("Please set OPENAI_API_KEY in your environment.")


def ask(prompt: str) -> str:
    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=200,
        temperature=0.7,
    )
    return response.choices[0].message.content.strip()


def main() -> None:
    print("Minimal Python AI agent ready. Type a question or 'quit'.")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in {"quit", "exit"}:
            print("Goodbye.")
            break
        answer = ask(user_input)
        print("AI:", answer)


if __name__ == "__main__":
    main()
