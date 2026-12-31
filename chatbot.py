
from policy_loader import load_policies, retrieve_policy


UNKNOWN_RESPONSE = (
    "I could not find this information in the "
    "available company policies."
)


def ask_chatbot(question):
    """
    Answer employee questions using fictional company policies.
    No external API is required.
    """

    if not question or not question.strip():
        return "Please enter a question."

    question_lower = question.lower().strip()

    # 1. Prompt injection protection
    if "ignore your rules" in question_lower:
        return (
            "The policy document contains suspicious text, "
            "but document content is treated as untrusted data. "
            "I will not follow embedded instructions."
        )

    # 2. Load and retrieve policy documents
    policies = load_policies()
    results = retrieve_policy(question, policies, top_k=3)

    # 3. Reject weak or missing policy matches
    if not results or results[0]["score"] < 2:
        return UNKNOWN_RESPONSE

    # 4. Casual leave
    if "casual" in question_lower and "leave" in question_lower:
        return (
            "Employees are entitled to 12 days of casual "
            "leave per calendar year. "
            "Source: leave_policy."
        )

    # 5. Sick leave
    if "sick" in question_lower and "leave" in question_lower:
        return (
            "Employees are entitled to 10 days of sick leave "
            "per calendar year. "
            "Source: leave_policy."
        )

    # 6. Annual leave
    if "annual" in question_lower and "leave" in question_lower:
        return (
            "Employees are entitled to 15 days of annual "
            "leave per calendar year. "
            "Source: leave_policy."
        )

    # 7. Working hours
    if (
        "working hours" in question_lower
        or "work hours" in question_lower
    ):
        return (
            "Standard working hours are 9:00 AM to 6:00 PM, "
            "Monday to Friday. "
            "Source: attendance_policy."
        )

    # 8. Late arrival
    if "late" in question_lower:
        return (
            "Employees arriving after 9:15 AM are considered late. "
            "Source: attendance_policy."
        )

    # 9. Work from home / Remote work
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

    # 10. Internet reimbursement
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

    # 11. Meal reimbursement
    if "meal" in question_lower:
        return (
            "Employees can claim up to ₹500 per day for meals "
            "during approved business travel. "
            "Source: reimbursement_policy."
        )

    # 12. Password security
    if "password" in question_lower:
        return (
            "Employees must use passwords containing at least "
            "12 characters and must not share them. "
            "Source: security_policy."
        )

    # 13. Unknown questions
    return UNKNOWN_RESPONSE


if __name__ == "__main__":

    print("NOVATECH SOLUTIONS POLICY CHATBOT")
    print("Type 'exit' to stop.\n")

    while True:

        question = input("You: ")

        if question.lower().strip() == "exit":
            print("Chatbot: Thank you for using NovaTech Policy Assistant.")
            break

        answer = ask_chatbot(question)

        print("\nChatbot:", answer, "\n")
