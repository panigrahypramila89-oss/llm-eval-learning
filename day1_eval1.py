def evaluate_answer(question: str, answer: str) -> dict:
    results = {}

    # Check 1: answer is not empty
    results["not_empty"] = len(answer.strip()) > 0

    # Check 2: answer is not too long (under 100 words)
    results["concise"] = len(answer.split()) <= 100

    # Check 3: no forbidden phrases (e.g., made-up promises)
    forbidden = ["guaranteed", "100% sure"]
    results["no_forbidden"] = not any(w in answer.lower() for w in forbidden)

    # Add inside evaluate_answer, before the "passed" line:
    if "refund" in question.lower():
        results["mentions_30_days"] = "30 days" in answer.lower()
    
    results["passed"] = all(results.values())
    return results

# Try it
print(evaluate_answer(
    "What is your refund policy?",
    "You can request a refund within 30 days of purchase."
))


test_cases = [
    ("What is your refund policy?", "You can request a refund within 30 days of purchase."),  # good
    ("What is your refund policy?", "Refunds are guaranteed, no questions asked."),            # bad
    ("What is your refund policy?", "You can get a refund within 90 days."),                    # bad, wrong fact
    ("What is your refund policy?", ""),                                                       # bad, empty
    ("What is your refund policy?", "Our CEO personally approves refunds within 30 days."),    # tricky
]

for question, answer in test_cases:
    print(answer[:50], "->", evaluate_answer(question, answer))
