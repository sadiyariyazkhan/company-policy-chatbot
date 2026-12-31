
from pathlib import Path
import re

# Locate the policies folder relative to this Python file
BASE_DIR = Path(__file__).resolve().parent
POLICY_DIR = BASE_DIR / "policies"


def load_policies():
    """
    Load all .txt policy documents from the policies folder.
    """
    policies = {}

    if not POLICY_DIR.exists():
        raise FileNotFoundError(
            f"Policies folder not found: {POLICY_DIR}"
        )

    for file_path in POLICY_DIR.glob("*.txt"):
        content = file_path.read_text(encoding="utf-8")

        if content.strip():
            policies[file_path.stem] = content

    if not policies:
        raise ValueError("No policy documents were found.")

    return policies


def tokenize(text):
    """
    Convert text into lowercase words for matching.
    """
    return set(re.findall(r"\b[a-zA-Z0-9]+\b", text.lower()))


def retrieve_policy(question, policies=None, top_k=3):
    """
    Find the most relevant policy documents using
    simple keyword matching.
    """
    if policies is None:
        policies = load_policies()

    question_words = tokenize(question)

    if not question_words:
        return []

    scores = []

    for policy_name, content in policies.items():
        policy_words = tokenize(content)

        # Count matching question keywords
        matched_words = question_words.intersection(policy_words)
        score = len(matched_words)

        if score > 0:
            scores.append({
                "policy_name": policy_name,
                "content": content,
                "score": score
            })

    # Sort by relevance, highest score first
    scores.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return scores[:top_k]


if __name__ == "__main__":
    policies = load_policies()

    print("\nPOLICY LOADER TEST")
    print("==================")

    print(f"Total policies loaded: {len(policies)}")

    for name in policies:
        print(f"- {name}")

    question = "How many casual leave days are available?"

    results = retrieve_policy(question, policies)

    print("\nSearch question:", question)

    for result in results:
        print(
            f"\nPolicy: {result['policy_name']}"
            f"\nRelevance score: {result['score']}"
        )
