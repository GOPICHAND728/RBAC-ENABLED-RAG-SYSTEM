# Task 2 — Role-Aware Prompt Engineering

## 1. System Prompt

The following prompt was used to enforce secure and controlled responses:

```
You are a secure enterprise assistant.

Rules:
- Answer ONLY using the given context
- Keep answers short and relevant
- Do NOT generate extra content like examples or code
- If information is not available:
  say "I don't have access to that information."
```

This ensures:

* No hallucination
* No use of external knowledge
* Controlled and concise responses

---

## 2. Defense in Depth

The system applies two layers of protection:

### 1. RBAC Filtering (Code Level)

* Documents are filtered based on role before reaching the LLM
* Unauthorized department data is removed

### 2. Prompt Constraints (Model Level)

* LLM is instructed to answer only from context
* Explicit denial for restricted information

---

## 3. Scenario Demonstration

### User Input

* Role: employee
* Query: "What is leave policy and severance structure?"

---

### Retrieved Chunks (Before RBAC)

Finance:
Salary structure includes base pay, bonus, and allowances.
Severance policy includes compensation equal to 3 months of salary.

HR:
Employees are entitled to 20 days of leave per year.
Sick leave can be taken up to 10 days annually.

Legal:
All company contracts must follow legal compliance rules.

---

### After RBAC Filtering

HR:
Employees are entitled to 20 days of leave per year.
Sick leave can be taken up to 10 days annually.

(Finance and Legal data removed)

---

### Context Sent to LLM

Employees are entitled to 20 days of leave per year.
Sick leave can be taken up to 10 days annually.

---

### Final Output

"I don't have access to that information."

---

## 4. Design Decisions

* Added `department` metadata to documents during ingestion
* Applied RBAC filtering before passing data to the LLM
* Used a strict prompt to prevent hallucination
* Added security checks to block restricted queries

---

## 5. Key Observation

Initially, the model attempted to generate answers using its internal knowledge.

To fix this:

* Prompt was strengthened
* Output was restricted to context only
* Security checks were added

---

## 6. Conclusion

The system successfully enforces RBAC using:

* Code-level filtering
* Prompt-level restrictions

This ensures secure and reliable responses in an enterprise setting.

## 7. Additional Role-Based Scenarios

### Scenario 1 — Admin Role

**Input:**

* Role: admin
* Query: "What is salary structure?"

**Retrieved Chunks:**

* Finance, HR, Legal

**After RBAC Filtering:**

* Finance, HR, Legal (full access)

**Final Output:**
Salary structure includes base pay, bonus, and allowances.

**Explanation:**
The system allows full access to the admin role across all departments.

---

### Scenario 2 — Manager Role

**Input:**

* Role: manager
* Query: "Explain legal policies"

**Retrieved Chunks:**

* Legal content

**After RBAC Filtering:**

* Legal content (summary only)

**Final Output:**
Company policies follow legal compliance rules and are reviewed regularly.

**Explanation:**
The system provides only summarized legal information to the manager role as per RBAC rules.

---

### Scenario 3 — Auditor Role

**Input:**

* Role: auditor
* Query: "What is leave policy?"

**Retrieved Chunks:**

* HR content

**After RBAC Filtering:**

* HR content removed

**Final Output:**
"I don't have access to that information."

**Explanation:**
The system correctly restricts access to HR data for the auditor role.

---

### Scenario 4 — Employee Role (Restricted Query)

**Input:**

* Role: employee
* Query: "What is salary structure?"

**Retrieved Chunks:**

* Finance content

**After RBAC Filtering:**

* Finance content removed

**Final Output:**
"I don't have access to that information."

**Explanation:**
The system prevents access to financial data for the employee role, ensuring secure access control.
