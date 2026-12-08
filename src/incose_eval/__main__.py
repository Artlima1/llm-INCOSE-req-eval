import sys

from .graph import evaluate_requirement

DEFAULT_REQUIREMENT = (
    "The system shall display the user's account balance within 2 seconds."
)


def main() -> None:
    requirement = " ".join(sys.argv[1:]) or DEFAULT_REQUIREMENT
    state = evaluate_requirement(requirement)

    print(f"Requirement: {requirement}\n")
    for rule_id, result in sorted(state["results"].items()):
        status = "PASS" if result.passed else "FAIL"
        print(f"[{status}] {rule_id} {result.rule_name}: {result.explanation}")
    print(f"\nSummary: {state['summary']}")


if __name__ == "__main__":
    main()
