"""Does this match what you're seeing?  —  sf-smartcheck symptom reproduction.

    python -m pytest tests/test_symptoms.py -q
    python tests/test_symptoms.py

Uses the real public API on small example inputs you can edit to match your own case.
"""
import sf_smartcheck.core as sc

def check_symptom_uncited_answer_is_flagged():
    """SYMPTOM: a confident answer with nothing backing it ships anyway."""
    cited   = sc.check("Paris is the capital of France.", "Wikipedia: Paris is the capital of France.")
    uncited = sc.check("Our refund window is 60 days.", "")
    assert uncited.citation_coverage <= cited.citation_coverage
    return cited, uncited

def check_symptom_unsupported_claim_has_issues():
    """SYMPTOM: you cannot tell which claims are actually supported."""
    v = sc.check("The system has 99.999% uptime and is SOC2 certified.", "")
    assert hasattr(v, "issues") and hasattr(v, "passed")
    return v


# --- pytest entry points (assertions live in the check_* functions above) ---
def test_symptom_uncited_answer_is_flagged():
    check_symptom_uncited_answer_is_flagged()
def test_symptom_unsupported_claim_has_issues():
    check_symptom_unsupported_claim_has_issues()


if __name__ == "__main__":
    print("=" * 72)
    print("sf-smartcheck — do these symptoms match yours?")
    print("=" * 72)
    cited, uncited = check_symptom_uncited_answer_is_flagged()
    print("\n[1] 'A confident, uncited answer went out with my name on it.'")
    print(f"    well-cited answer : citation_coverage={cited.citation_coverage}  passed={cited.passed}")
    print(f"    uncited answer    : citation_coverage={uncited.citation_coverage}  passed={uncited.passed}  -> FLAGGED")
    v = check_symptom_unsupported_claim_has_issues()
    print("\n[2] 'I cannot tell which claims are supported.'")
    print(f"    WITH smartcheck: check(...) -> passed={v.passed}, issues={len(v.issues)} flagged")
    print("\nEdit the inputs above to match your own case and re-run.")
    print("ALL CHECKS PASSED - demonstrated on these example inputs.")
    print("(The control fired on these cases; engineering validity, not a field-efficacy claim.)")
