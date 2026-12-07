import os
import json
import requests

# Groq API details
API_URL = "https://api.groq.com/openai/v1/chat/completions"
API_KEY = os.environ.get("GROQ_API_KEY")
MODEL = "qwen/qwen3.8-27b"

if not API_KEY:
    raise ValueError("GROQ_API_KEY is not set.")

# Five test tickets
tickets = [
    ("I was charged twice for my monthly subscription.", "Billing"),
    ("The application crashes whenever I open it.", "Technical Support"),
    ("I forgot my password and cannot log in to my account.", "Account Access"),
    ("My order has not arrived even though the delivery date has passed.", "Shipping"),
    ("I received a damaged product and would like my money back.", "Refund")
]

categories = [
    "Billing",
    "Technical Support",
    "Account Access",
    "Shipping",
    "Refund"
]

# Zero-shot prompt
zero_shot = """
You are a support-ticket classification assistant.
Classify the ticket into exactly one category:
Billing, Technical Support, Account Access, Shipping, or Refund.
Return only the category name. No explanation.
"""

# Few-shot prompt
few_shot = """
You are a support-ticket classification assistant.
Classify the ticket into exactly one category:
Billing, Technical Support, Account Access, Shipping, or Refund.

Examples:
Ticket: My payment was deducted twice.
Label: Billing

Ticket: The app displays an error when opened.
Label: Technical Support

Ticket: I cannot log in because I forgot my password.
Label: Account Access

Ticket: My package is delayed.
Label: Shipping

Ticket: I received a defective product and need my money back.
Label: Refund

Return only the category name. No explanation.
"""

# JSON prompt
json_prompt = """
You are a support-ticket classification assistant.
Classify the ticket into exactly one category:
Billing, Technical Support, Account Access, Shipping, or Refund.

Return valid JSON only in this format:
{
  "ticket": "original ticket message",
  "category": "category name",
  "confidence": "high, medium, or low"
}
Do not include Markdown code fences or explanations.
"""

# Function to call Groq API
def ask_ai(prompt, ticket):
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL,
        "temperature": 0,
        "messages": [
            {"role": "system", "content": prompt},
            {"role": "user", "content": ticket}
        ]
    }

    response = requests.post(
        API_URL,
        headers=headers,
        json=payload,
        timeout=120
    )

    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"].strip()


# Run zero-shot and few-shot tests
zero_score = 0
few_score = 0
json_score = 0

zero_results = []
few_results = []
json_results = []

for number, (ticket, expected) in enumerate(tickets, start=1):
    print(f"\nTicket {number}: {ticket}")
    print("Expected:", expected)

    # Zero-shot
    zero_result = ask_ai(zero_shot, ticket)
    zero_results.append(zero_result)
    if zero_result.lower().strip() == expected.lower():
        zero_score += 1
    print("Zero-shot:", zero_result)

    # Few-shot
    few_result = ask_ai(few_shot, ticket)
    few_results.append(few_result)
    if few_result.lower().strip() == expected.lower():
        few_score += 1
    print("Few-shot:", few_result)

    # JSON test
    json_result = ask_ai(json_prompt, ticket)
    json_results.append(json_result)

    try:
        parsed = json.loads(json_result)
        valid = (
            isinstance(parsed, dict)
            and parsed.get("ticket") == ticket
            and parsed.get("category") in categories
            and parsed.get("confidence") in ["high", "medium", "low"]
            and set(parsed.keys()) == {"ticket", "category", "confidence"}
        )
    except (json.JSONDecodeError, TypeError):
        valid = False

    if valid:
        json_score += 1

    print("JSON response:", json_result)
    print("Valid JSON:", valid)

# Final scores
print("\n========== FINAL SCORES ==========")
print("Zero-shot score:", zero_score, "/ 5")
print("Few-shot score:", few_score, "/ 5")
print("Valid JSON score:", json_score, "/ 5")

# Save results
with open("test_results.txt", "w", encoding="utf-8") as file:
    file.write("ZERO-SHOT RESULTS\n")
    for result in zero_results:
        file.write(result + "\n")

    file.write("\nFEW-SHOT RESULTS\n")
    for result in few_results:
        file.write(result + "\n")

    file.write("\nJSON RESULTS\n")
    for result in json_results:
        file.write(result + "\n")

    file.write("\nFINAL SCORES\n")
    file.write(f"Zero-shot: {zero_score}/5\n")
    file.write(f"Few-shot: {few_score}/5\n")
    file.write(f"Valid JSON: {json_score}/5\n")

print("\nResults saved in test_results.txt")