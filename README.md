#Day-01    Python and Groq API

Overview

Day 01 focuses on learning how to connect Python applications with Groq AI using the LLM library and direct API requests.

Programs Completed

1. Groq Demo ("1_groq_demo.py")

- Connected Python with Groq AI.
- Sent a prompt to the AI model.
- Generated a simple explanation of Artificial Intelligence.

2. Groq Message Response ("2_groq_message_response.py")

- Learned how to send messages to an AI model.
- Used system instructions to guide the AI response.
- Made two independent API calls.

3. Groq Chat ("3_groq_chat.py")

- Learned multi-turn conversations.
- Used a Conversation object.
- Understood how AI remembers previous messages within a conversation.

4. Direct API Request ("request_api.py")

- Used Python requests to connect directly to the Groq API.
- Sent messages using the Chat Completions API.
- Received and displayed the AI response.
- Verified successful execution with HTTP Status Code 200.

Technologies Used

- Python
- Groq API
- LLM Library
- Requests Library
- VS Code

Installation

Install the required packages:

pip install llm
pip install llm-groq
pip install requests

Learning Outcomes

- Understanding AI prompts.
- Connecting Python with Groq AI.
- Using system instructions.
- Understanding independent and multi-turn conversations.
- Sending direct API requests.
- Handling API responses.

Status

All four Day-01 programs completed successfully.



#Day-02    Support Ticket Classification

Objective

To classify customer support tickets using Zero-shot and Few-shot prompting and evaluate structured JSON responses.

Question 1 – Test Tickets

Created five fictional support tickets with the correct categories:

- Billing
- Technical Support
- Account Access
- Shipping
- Refund

Question 2 – Prompt Comparison

Compared Zero-shot and Few-shot prompting using the same five test tickets and the same AI model settings.

Question 3 – JSON Output

Used a JSON prompt to classify all five support tickets and checked the validity of the responses.

Question 4 – Final Results

Evaluation| Score
Zero-shot| 5/5
Few-shot| 5/5
Valid JSON| 5/5

Model and Settings

- Model: qwen/qwen3.8-27b
- Temperature: 0

Limitation

The classifier may sometimes assign an incorrect category when a customer message is unclear or contains multiple issues.

Conclusion

Both prompting methods correctly classified all five tickets. All five JSON responses were valid.

Files

- question1_tickets.md
- question2_prompt_comparison.md
- question3_json_results.md
- question4_submission.md
- run_tests.py
- test_results.txt

Status

Completed



#Day-03    Retrieval-Augmented Generation (RAG)

Overview

This assignment focuses on understanding Retrieval-Augmented Generation (RAG) using Python and Large Language Models (LLMs).

Objectives

- Understand the RAG workflow.
- Explore document chunking techniques.
- Perform keyword-based and vector-based retrieval.
- Compare retrieval results using different TOP_K values.
- Understand the importance of relevant context in AI-generated answers.

Technologies Used

- Python
- Qwen LLM
- MiniLM
- Retrieval-Augmented Generation (RAG)
- Kaggle Notebook
- GPU (T4)

Tasks Completed

1. Loaded the Qwen language model.
2. Explored responses without RAG.
3. Performed document chunking.
4. Compared keyword-based and vector-based retrieval.
5. Tested different TOP_K settings (1 and 2).
6. Explored the impact of additional context on generated answers.

Learning Outcomes

- Understood the basic RAG pipeline.
- Learned document chunking and retrieval.
- Compared keyword and vector search.
- Understood how relevant evidence helps improve grounded AI responses.

Status

Completed



#Day-04     Tool Calling & Model Context Protocol (MCP)

Overview

This assignment focuses on Tool Calling and Model Context Protocol (MCP) using Python and AI models.

Objectives

- Understand Tool Calling.
- Learn about Model Context Protocol (MCP).
- Explore how AI models interact with external tools.
- Execute the provided Kaggle notebook.

Technologies Used

- Python
- Kaggle Notebook
- Model Context Protocol (MCP)
- MCP CLI

Tasks Completed

- Set up the Kaggle notebook environment.
- Executed the provided notebook cells.
- Explored Tool Calling and Model Context Protocol concepts.

Learning Outcomes

- Understood the basics of Tool Calling.
- Learned about MCP.
- Explored how tools can be connected with AI models.

Status

Completed



``
