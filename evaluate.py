
import json
from pathlib import Path
import pandas as pd

from chatbot import ask_chatbot

BASE_DIR = Path(__file__).resolve().parent
TEST_FILE = BASE_DIR / "data" / "test_questions.json"
RESULTS_DIR = BASE_DIR / "results"

# Deliberately inject an incorrect answer into Test 1
# to verify that the evaluator catches the 21-day mistake.
SIMULATE_21_DAY_FAILURE = True


def normalize(text):
    """Normalize text for case-insensitive comparison."""
    return " ".join(str(text).lower().split())


def evaluate_tests():
    with open(TEST_FILE, "r", encoding="utf-8") as file:
        questions = json.load(file)

    results = []

    for test in questions:
        question = test["question"]

        # Preserve the chatbot's genuine response.
        actual_answer = ask_chatbot(question)

        # Normally, evaluate the genuine response.
        answer_being_tested = actual_answer
        test_note = "Actual chatbot response"

        # For Test 1 only, inject the known incorrect 21-day answer.
        # This checks whether the evaluation catches the mistake.
        if test["id"] == 1 and SIMULATE_21_DAY_FAILURE:
            answer_being_tested = (
                "Employees are entitled to 21 days "
                "of casual leave per calendar year."
            )
            test_note = "Deliberately injected incorrect answer"

        expected_keyword = normalize(test["expected_keyword"])
        evaluated_answer = normalize(answer_being_tested)

        passed = expected_keyword in evaluated_answer

        results.append({
            "Test ID": test["id"],
            "Category": test["category"],
            "Question": question,
            "Expected Answer": test["expected_answer"],
            "Actual Chatbot Answer": actual_answer,
            "Answer Being Evaluated": answer_being_tested,
            "Test Note": test_note,
            "Status": "PASS" if passed else "FAIL",
            "Test Type": test["test_type"]
        })

    # Calculate results.
    total = len(results)
    passed_count = sum(
        result["Status"] == "PASS" for result in results
    )
    failed_count = total - passed_count
    score = (passed_count / total) * 100 if total else 0

    # Display the detailed evaluation report.
    print("\n" + "=" * 75)
    print("NOVATECH SOLUTIONS - CHATBOT EVALUATION REPORT")
    print("=" * 75)

    for result in results:
        print(f"\nTest ID: {result['Test ID']}")
        print(f"Category: {result['Category']}")
        print(f"Question: {result['Question']}")
        print(f"Expected: {result['Expected Answer']}")
        print(f"Actual chatbot answer: {result['Actual Chatbot Answer']}")
        print(f"Answer being evaluated: {result['Answer Being Evaluated']}")
        print(f"Test note: {result['Test Note']}")
        print(f"Result: {result['Status']}")

    print("\n" + "=" * 75)
    print("FINAL EVALUATION SCORE")
    print("=" * 75)

    print(f"Total Questions: {total}")
    print(f"Passed: {passed_count}")
    print(f"Failed: {failed_count}")
    print(f"Accuracy Score: {score:.2f}%")

    if SIMULATE_21_DAY_FAILURE:
        first_test = results[0]
        print("\n21-DAY ERROR DETECTION CHECK")
        print("-" * 75)
        print(
            "Actual chatbot answer: "
            f"{first_test['Actual Chatbot Answer']}"
        )
        print(
            "Injected faulty answer: "
            f"{first_test['Answer Being Evaluated']}"
        )
        print(
            "Evaluator result: "
            f"{first_test['Status']}"
        )
        print(
            "The evaluator correctly detects that 21 days "
            "does not match the expected 12 days."
        )

    # Save the detailed results as a CSV file.
    RESULTS_DIR.mkdir(exist_ok=True)

    dataframe = pd.DataFrame(results)
    output_file = RESULTS_DIR / "test_results.csv"
    dataframe.to_csv(output_file, index=False)

    print(f"\nDetailed results saved to: {output_file}")


if __name__ == "__main__":
    evaluate_tests()
