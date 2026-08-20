# Task 4 — Client Brief


## 1. What This System Does

This system helps users ask questions and get answers from company documents. It uses artificial intelligence (AI) to find relevant information and respond in natural language.

At the same time, it ensures that users can only access information they are allowed to see based on their role (for example: admin, manager, employee, auditor).

---

## 2. What Prompt Engineering Does

Prompt engineering is how we guide the AI to behave correctly.

We give the AI clear instructions such as:

* Only answer from the provided information
* Do not guess or make up answers
* Do not reveal restricted data

This helps the system give accurate and safe responses.

---

## 3. Why Prompt Alone Is Not Enough

Even with good instructions, AI can sometimes behave unexpectedly.

That is why we added another layer called **access control (RBAC)**:

* The system removes restricted data before it reaches the AI
* The AI is then instructed to only use the remaining data

This combination ensures better security and reliability.

---

## 4. What Needs to Be Monitored

Over time, the system should be monitored for:

* Incorrect or unexpected answers
* Attempts by users to bypass restrictions
* Changes in company documents
* Performance of the AI model

Regular checks help maintain accuracy and security.

---

## 5. What Could Go Wrong

Some possible risks include:

* The AI may try to guess answers if not properly controlled
* Users may attempt to trick the system (prompt injection)
* Incorrect data in documents may lead to wrong answers

These risks are reduced by using strict rules, filtering, and continuous monitoring.

---

## 6. Summary

This system combines:

* Smart document retrieval
* Role-based access control
* Controlled AI responses

This ensures that users get helpful answers while keeping sensitive information secure.
