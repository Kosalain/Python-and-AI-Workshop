import llm

model = llm.get_model("groq/openai/gpt-oss-120b")

# Standing rule for this call
tutor_rule = (
    "You are a Python tutor for beginners. "
    "Explain in 2 short sentences and give one simple example."
)

# 1. First API call
response_1 = model.prompt(
    "What is a Python list?",
    system=tutor_rule,
)

print("Call 1 (list):")
print(response_1.text())
print("-" * 40)

# 2. Second independent call
response_2 = model.prompt(
    "What is a Python dictionary?",
    system=tutor_rule,
)

print("Call 2 (dictionary - independent):")
print(response_2.text())
print("-" * 40)
