import os
from src.rag_pipeline import get_answer

# ==============================
# 🧪 Test Dataset
# ==============================
test_cases = [
    # ✅ exact
    {"query": "What is your return policy?", "expected_keywords": ["return", "30"]},
    {"query": "How long does shipping take?", "expected_keywords": ["5", "7", "business"]},
    {"query": "Is cash on delivery available?", "expected_keywords": ["cash", "delivery"]},

    # 🔁 paraphrase
    {"query": "Can I return my product?", "expected_keywords": ["return"]},
    {"query": "delivery time in days", "expected_keywords": ["business", "days"]},
    {"query": "Do you support COD?", "expected_keywords": ["cash", "delivery"]},
    {"query": "I want warranty for product", "expected_keywords": ["warranty"]},

    # 🧠 intent variation
    {"query": "My order arrived damaged", "expected_keywords": ["48", "damaged"]},
    {"query": "payment failed money deducted", "expected_keywords": ["refund"]},
    {"query": "track my shipment", "expected_keywords": ["tracking"]},

    # 🔴 out of scope
    {"query": "Where is your office located?", "expected_keywords": None},
    {"query": "What is the weather today?", "expected_keywords": None},
]

# ==============================
# 📊 Evaluation
# ==============================
total = len(test_cases)
correct = 0
fallback_correct = 0

print("\n===== RAG Evaluation =====\n")

for case in test_cases:
    query = case["query"]
    expected = case["expected_keywords"]

    result = get_answer(query)
    predicted_text = result["answer"].lower()
    is_fallback = not result["found"]

    # ==============================
    # 🎯 Decision
    # ==============================
    if expected is None:
        if is_fallback:
            correct += 1
            fallback_correct += 1
            status = "✅ Correct fallback"
        else:
            status = "❌ Should fallback"
    else:
        if (not is_fallback) and any(k in predicted_text for k in expected):
            correct += 1
            status = "✅ Correct answer"
        else:
            status = "❌ Incorrect answer"

    print(f"Query: {query}")
    print(f"Result: {status}\n")

# ==============================
# 📈 Final Metrics
# ==============================
accuracy = (correct / total) * 100

print("===== SUMMARY =====")
print(f"Total Tests: {total}")
print(f"Overall Accuracy: {accuracy:.2f}%")
print(f"Correct Fallbacks: {fallback_correct}")
print("====================\n")