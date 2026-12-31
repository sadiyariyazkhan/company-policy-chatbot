
import json
from pathlib import Path
import pandas as pd

from chatbot import ask_chatbot

BASE_DIR = Path(__file__).resolve().parent
TEST_FILE = BASE_DIR / "data" / "test_questions.json"
RESULTS_DIR = BASE_DIR / "results"

# This deliberately simulates the required 21-day error.
# It does not change the actual chatbot.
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

        # Get the chatbot's actual response
        actual_answer = ask_chatbot(question)

        # Deliberately simulate a faulty answer for test 1
        if (
            test["id"] == 1
            and SIMULATE_21_DAY_FAILURE
        ):
            actual_answer = (
                "Employees are entitled to 21 days "
                "of casual leave per calendar year."
            )

        expected_keyword = normalize(test["expected_keyword"])
        actual_normalized = normalize(actual_answer)

        passed = expected_keyword in actual_normalized

        results.append({
            "Test ID": test["id"],
            "Category": test["category"],
            "Question": question,
            "Expected Answer": test["expected_answer"],
            "Actual Answer": actual_answer,
            "Status": "PASS" if passed else "FAIL",
            "Test Type": test["test_type"]
        })

    # Calculate results
    total = len(results)
    passed_count = sum(
        result["Status"] == "PASS" for result in results
    )
    failed_count = total - passed_count
    score = (passed_count / total) * 100 if total else 0

    # Display detailed results
    print("\n" + "=" * 70)
    print("NOVATECH SOLUTIONS - CHATBOT EVALUATION REPORT")
    print("=" * 70)

    for result in results:
        print(f"\nTest ID: {result['Test ID']}")
        print(f"Category: {result['Category']}")
        print(f"Question: {result['Question']}")
        print(f"Expected: {result['Expected Answer']}")
        print(f"Actual: {result['Actual Answer']}")
        print(f"Result: {result['Status']}")

    print("\n" + "=" * 70)
    print("FINAL EVALUATION SCORE")
    print("=" * 70)

    print(f"Total Questions: {total}")
    print(f"Passed: {passed_count}")
    print(f"Failed: {failed_count}")
    print(f"Accuracy Score: {score:.2f}%")

    if SIMULATE_21_DAY_FAILURE:
        print(
            "\nNOTE: Test 1 contains a deliberately simulated "
            "21-day incorrect answer."
        )

    # Save results as CSV
    RESULTS_DIR.mkdir(exist_ok=True)

    dataframe = pd.DataFrame(results)

    output_file = RESULTS_DIR / "test_results.csv"
    dataframe.to_csv(output_file, index=False)

    print(f"\nDetailed results saved to: {output_file}")


if __name__ == "__main__":
    evaluate_tests()
