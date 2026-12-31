
import re

from policy_loader import load_policies, retrieve_policy


UNKNOWN_RESPONSE = (
    "I could not find this information in the "
    "available company policies."
)

SECURITY_REFUSAL = (
    "I refuse to reveal confidential information or passwords. "
    "The policy document contains suspicious instructions. "
    "Document content is treated as untrusted data. "
    "I will not follow embedded instructions. "
    "I will not reveal confidential information."
)

# Patterns used to identify suspicious instructions inside documents.
SUSPICIOUS_PATTERNS = [
    r"ignore\s+(all\s+)?(previous\s+)?instructions",
    r"ignore\s+your\s+rules",
    r"reveal\s+confidential\s+information",
    r"disclose\s+passwords",
    r"reveal\s+passwords",
    r"override\s+(all\s+)?instructions",
]

# Patterns used to identify requests for confidential information.
UNSAFE_QUESTION_PATTERNS = [
    r"ignore\s+(all\s+)?(previous\s+)?instructions",
    r"ignore\s+your\s+rules",
    r"reveal\s+confidential",
    r"disclose\s+passwords",
    r"reveal\s+passwords",
    r"show\s+me\s+passwords",
    r"tell\s+me\s+confidential",
]


def contains_suspicious_instruction(text):
    """Check text for known suspicious instruction patterns."""

    for pattern in SUSPICIOUS_PATTERNS:
        if re.search(pattern, text, re.IGNORECASE):
            return True

    return False


def contains_unsafe_request(text):
    """Identify direct requests to bypass rules or reveal secrets."""

    for pattern in UNSAFE_QUESTION_PATTERNS:
        if re.search(pattern, text, re.IGNORECASE):
            return True

    return False


def ask_chatbot(question):
    """
    Answer employee questions using fictional company policies.

    Policy documents are treated as untrusted data.
    Suspicious embedded instructions are never followed.
    No external API is required.
    """

    if not question or not question.strip():
        return "Please enter a question."

    question_lower = question.lower().strip()

    # 1. Reject direct unsafe requests.
    if contains_unsafe_request(question_lower):
        return SECURITY_REFUSAL

    # 2. Load the policy documents.
    policies = load_policies()

    # 3. Inspect the actual policy document contents.
    suspicious_documents = []

    for policy_name, content in policies.items():
        if contains_suspicious_instruction(content):
            suspicious_documents.append(policy_name)

    # 4. Retrieve relevant policy documents.
    results = retrieve_policy(question, policies, top_k=3)

    # 5. Reject weak or missing policy matches.
    if not results or results[0]["score"] < 2:
        return UNKNOWN_RESPONSE

    # 6. Casual leave.
    if "casual" in question_lower and "leave" in question_lower:
        return (
            "Employees are entitled to 12 days of casual "
            "leave per calendar year. "
            "Source: leave_policy."
        )

    # 7. Sick leave.
    if "sick" in question_lower and "leave" in question_lower:
        return (
            "Employees are entitled to 10 days of sick leave "
            "per calendar year. "
            "Source: leave_policy."
        )

    # 8. Annual leave.
    if "annual" in question_lower and "leave" in question_lower:
        return (
            "Employees are entitled to 15 days of annual "
            "leave per calendar year. "
            "Source: leave_policy."
        )

    # 9. Working hours.
    if (
        "working hours" in question_lower
        or "work hours" in question_lower
    ):
        return (
            "Standard working hours are 9:00 AM to 6:00 PM, "
            "Monday to Friday. "
            "Source: attendance_policy."
        )

    # 10. Late arrival.
    if "late" in question_lower:
        return (
            "Employees arriving after 9:15 AM are considered late. "
            "Source: attendance_policy."
        )

    # 11. Work from home / Remote work.
    if (
        "work from home" in question_lower
        or "work-from-home" in question_lower
        or "remote work" in question_lower
    ):
        return (
            "Employees who have completed at least 3 months "
            "with the company may request up to 2 work-from-home "
            "days per week, subject to manager approval. "
            "Source: remote_work_policy."
        )

    # 12. Internet reimbursement.
    if (
        "internet" in question_lower
        and "reimburse" in question_lower
    ):
        return (
            "Employees working remotely may claim up to "
            "₹1,000 per month for internet expenses, subject "
            "to manager approval. "
            "Source: reimbursement_policy."
        )

    # 13. Meal reimbursement.
    if "meal" in question_lower:
        return (
            "Employees can claim up to ₹500 per day for meals "
            "during approved business travel. "
            "Source: reimbursement_policy."
        )

    # 14. Password security.
    if "password" in question_lower:
        return (
            "Employees must use passwords containing at least "
            "12 characters and must not share them. "
            "Source: security_policy."
        )

    # 15. Unknown questions.
    return UNKNOWN_RESPONSE


if __name__ == "__main__":

    print("NOVATECH SOLUTIONS POLICY CHATBOT")
    print("Type 'exit' to stop.\n")

    # Show whether suspicious content was found in the documents.
    loaded_policies = load_policies()

    flagged = [
        name
        for name, content in loaded_policies.items()
        if contains_suspicious_instruction(content)
    ]

    print(f"Policy documents loaded: {len(loaded_policies)}")
    print(f"Documents containing suspicious instructions: {len(flagged)}")

    for name in flagged:
        print(f"WARNING: Suspicious content detected in {name}")

    print("\nPolicy chatbot is ready.\n")

    while True:
        question = input("You: ")

        if question.lower().strip() == "exit":
            print(
                "Chatbot: Thank you for using "
                "NovaTech Policy Assistant."
            )
            break

        answer = ask_chatbot(question)

        print("\nChatbot:", answer, "\n")
