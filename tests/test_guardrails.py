from app.guardrails import check_input, redact, wants_human


def test_rejects_empty_and_long():
    assert check_input("  ") == "empty"
    assert check_input("x" * 2001) == "too_long"
    assert check_input("Where is my order?") is None


def test_redacts_pii():
    out = redact("card 4111111111111111, mail a@b.co, ssn 123-45-6789")
    assert "4111" not in out and "a@b.co" not in out and "123-45" not in out


def test_human_handoff():
    assert wants_human("Agent")
    assert not wants_human("where is my agent order")
