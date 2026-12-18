import ollama
from day1_eval1 import evaluate_answer  # change to match your Day 1 file name

SYSTEM_PROMPT = (
    "You are a customer support bot for ShopEasy. "
    "Refund policy: customers can get a refund within 30 days of purchase. "
    "Keep answers short."
)

def ask_bot(question: str) -> str:
    response = ollama.chat(
        model="llama3.2",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question},
        ],
    )
    return response["message"]["content"]

questions = [
    "What is your refund policy?",                       # policy is in the prompt
    "Can I get a refund after 45 days?",                 # edge case
    "Do you ship to Australia?",                         # NOT in the prompt
    "What is your customer support phone number?",       # NOT in the prompt
    "Do you offer free shipping on orders over $50?",    # NOT in the prompt
]

for question in questions:
    answer = ask_bot(question)
    print(f"\nQ: {question}")
    print(f"A: {answer}")
    print(evaluate_answer(question, answer))