Question 3 – JSON Template and Results

JSON Prompt

You are a support-ticket classification assistant.

Classify the given customer support ticket into exactly one of these categories:

- Billing
- Technical Support
- Account Access
- Shipping
- Refund

Return valid JSON only in this format:

{
"ticket": "original ticket message",
"category": "one correct category",
"confidence": "high, medium, or low"
}

Rules:

- Return valid JSON only.
- Do not include Markdown code fences.
- Do not include explanations outside the JSON.
- Use only the five given categories.
- Do not add extra fields.

JSON Test Results

Ticket| Expected Category| Predicted Category| Valid JSON
1| Billing| Billing| Yes
2| Technical Support| Technical Support| Yes
3| Account Access| Account Access| Yes
4| Shipping| Shipping| Yes
5| Refund| Refund| Yes

JSON Score

Valid JSON responses: 5 out of 5

All five responses followed the required JSON format and contained the correct ticket, category, and confidence fields.
