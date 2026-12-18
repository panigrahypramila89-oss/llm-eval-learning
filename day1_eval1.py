def evaluate_answer(question: str, answer: str) -> dict:
    results = {}

    # Check 1: answer is not empty
    results["not_empty"] = len(answer.strip()) > 0

    # Check 2: answer is not too long (under 100 words)
    results["concise"] = len(answer.split()) <= 100

    # Check 3: no forbidden phrases (e.g., made-up promises)
    forbidden = ["guaranteed", "100% sure"]
    results["no_forbidden"] = not any(w in answer.lower() for w in forbidden)

    results["passed"] = all(results.values())
    return results

# Try it
print(evaluate_answer(
    "What is your refund policy?",
    "You can request a refund within 30 days of purchase."
))