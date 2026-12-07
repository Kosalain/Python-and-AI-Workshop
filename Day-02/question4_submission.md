Question 4 – Final Submission

1. Zero-shot Prompt

You are a support-ticket classification assistant.

Classify the ticket into exactly one category:
Billing, Technical Support, Account Access, Shipping, or Refund.

Return only the category name. No explanation.

2. Few-shot Prompt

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

3. Routing Scores

Prompt Type| Correct Predictions
Zero-shot| 5/5
Few-shot| 5/5

4. JSON Score

Valid JSON responses: 5/5

5. Model and Settings

- Model: qwen/qwen3.8-27b
- Temperature: 0

6. Limitation

The classifier may sometimes assign an incorrect category when a customer message is unclear or contains multiple issues.

Conclusion

Both zero-shot and few-shot prompts correctly classified all five support tickets. The JSON prompt also produced five valid JSON responses out of five.
