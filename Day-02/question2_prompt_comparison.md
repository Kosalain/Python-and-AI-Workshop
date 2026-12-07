Question 2 – Zero-shot and Few-shot Prompt Comparison

Zero-shot Prompt

You are a support-ticket classification assistant.

Classify the given customer support ticket into exactly one of these categories:

- Billing
- Technical Support
- Account Access
- Shipping
- Refund

Read the ticket carefully and return only the correct category name. Do not provide explanations.

Few-shot Prompt

You are a support-ticket classification assistant.

Classify each customer support ticket into exactly one of these categories:

- Billing
- Technical Support
- Account Access
- Shipping
- Refund

Examples:

Ticket: My payment was deducted twice.
Label: Billing

Ticket: The application shows an error when I open it.
Label: Technical Support

Ticket: I cannot access my account because I forgot my password.
Label: Account Access

Ticket: My package is delayed and has not been delivered.
Label: Shipping

Ticket: I received a defective product and need my money back.
Label: Refund

Now classify the given customer support ticket.

Return only the correct category name. Do not provide explanations.

Comparison Settings

- Same AI model for both prompts.
- Same temperature setting.
- Same five test tickets.
