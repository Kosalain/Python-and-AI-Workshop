import llm

model = llm.get_model("groq/openai/gpt-oss-120b")

# Standing rule for this call
tutor_rule = (
    "You are a Python tutor for beginners. "
    "Explain in 2 short sentences and give one simple example."
)

# Multi-turn chat: using a Conversation object
chat = model.conversation()

turn_1 = chat.prompt(
    "How do I loop through ['apple', 'milk', 'rice', 'maggi', 'mushroom', 'chat-masala']?",
    system=tutor_rule,
)

print("Chat Turn 1:")
print(turn_1.text())

# Follow-up in the SAME conversation
turn_2 = chat.prompt(
    "How do I print only items starting with 'm'?",
    system=tutor_rule,
)

print("Chat Turn 2 (remembers Turn 1):")
print(turn_2.text())
