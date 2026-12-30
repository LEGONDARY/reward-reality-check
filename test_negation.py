# Local negation-routing tests for the hard-rule helper.
# Run: python3 test_negation.py
src = open(__file__.replace("test_negation.py", "reward_reality_check.py")).read().split("class ")[0]
src = "\n".join(l for l in src.splitlines() if "from genlayer" not in l and not l.startswith("# {"))
ns = {}
exec(src, ns)
cases = [
    ("You do not need to upload your passport. Free program, officially confirmed reward.", False),
    ("Upload your passport to claim points.", True),
    ("No deposit required. You do not need to upload your passport.", False),
    ("Deposit to earn points and guaranteed profit.", True),
    ("No guaranteed profit; reward unconfirmed, free tasks.", False),
    ("Optional: upload your passport for a bonus badge.", False),
    ("New, free program, officially confirmed reward. You are under no obligation to upload your passport.", False),
    ("Upload your passport. No exceptions for this program.", True),
]
for text, exp in cases:
    got = any(ns["_marker_is_affirmative"](text.lower(), m) for m in ns["HARD_SKIP_MARKERS"])
    print(got, "expected", exp, "|", text[:65])
    assert got == exp, text
print("ALL_LOCAL_TESTS_PASS")
