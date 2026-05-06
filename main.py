import json
from difflib import get_close_matches


def load_data(file_path: str) -> dict:
    with open(file_path, "r") as file:
        return json.load(file)


def save_data(file_path: str, data: dict):
    with open(file_path, "w") as file:
        json.dump(data, file, indent=2)


def find_best_match(user_q: str, questions: list[str]) -> str | None:
    matches = get_close_matches(user_q, questions, n=1, cutoff=0.6)
    return matches[0] if matches else None


def get_answer(question: str, data: dict) -> str | None:
    for q in data["questions"]:
        if q["question"] == question:
            return q["answer"]
    return None


def chatbot():
    data = load_data("data.json")

    print("🤖 Chatbot ready! Type 'quit' to exit.\n")

    while True:
        user_input = input("You: ").lower().strip()

        if user_input == "quit":
            print("Bot: Bye 👋")
            break

        best_match = find_best_match(
            user_input,
            [q["question"] for q in data["questions"]]
        )

        if best_match:
            answer = get_answer(best_match, data)
            print(f"Bot: {answer}")
        else:
            print("Bot: I don't know the answer. Teach me!")
            new_answer = input("Type the answer (or 'skip'): ").strip()

            if new_answer.lower() != "skip":
                data["questions"].append({
                    "question": user_input,
                    "answer": new_answer
                })
                save_data("data.json", data)
                print("Bot: Thanks! I learned something new 👍")


if __name__ == "__main__":
    chatbot()
