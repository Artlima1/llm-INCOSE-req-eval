import sys

from .graph import evaluate_requirement
from .nodes import rule_sort_key

DEFAULT_REQUIREMENT = (
    "The system shall display the user's account balance within 2 seconds."
)


def main() -> None:
    requirement = " ".join(sys.argv[1:]) or DEFAULT_REQUIREMENT
    state = evaluate_requirement(requirement)

    print(f"Requirement: {requirement}\n")
    for rule_id, result in sorted(state["results"].items(), key=lambda x: rule_sort_key(x[0])):
        status = "PASS" if result.passed else "FAIL"
        print(f"[{status}] {rule_id} {result.rule_name}: {result.explanation}")

    for rule_id, err in sorted(state.get("errors", {}).items(), key=lambda x: rule_sort_key(x[0])):
        print(f"[ERROR] {rule_id}: {err}")

    print(f"\nSummary: {state['summary']}")


if __name__ == "__main__":
    main()