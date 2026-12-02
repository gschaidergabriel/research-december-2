import clay

GOOD = """// title: x
module lab.msg.demo
hypothesis h_demo // F is affine on the sampled range
invariant inv_demo // norm of R_t stays bounded
promotion h_demo -> sandbox -> replicated -> artifact
EVIDENCE: room#12 shows residual 0
RESULT: ok
"""


def test_good_message_parses():
    r = clay.parse(GOOD)
    assert r["ok"] and not r["errors"] and r["constructs"]


def test_markdown_and_fences_fail():
    assert not clay.parse("# Title\n\nSome prose.\n```python\nx=1\n```\n")["ok"]


def test_prose_line_without_comment_marker_fails():
    assert not clay.parse("this is just prose\n")["ok"]


def test_empty_fails():
    assert not clay.parse("")["ok"]


def test_architecture_and_fn_blocks():
    t = "module a.b.c\narchitecture arch {\nstateAuthority core\npath sense -> gate -> broadcast\n}\nfn step(R_t, E_t) {\nreturn F(R_t, E_t)\n}\n"
    assert clay.parse(t)["ok"]


def test_unclosed_block_fails():
    assert not clay.parse("module a.b.c\nfn step(R_t) {\nreturn 1\n")["ok"]


def test_message_builder_roundtrip():
    m = clay.message("07 Attention", "10 Causal", "room#3", "hypothesis h1 // claim\nEVIDENCE: room#3 supports")
    assert clay.parse(m)["ok"] and "07 Attention" in m


def test_repair_calls_model_once_and_returns_parseable():
    calls = []
    fixed = clay.repair("not clay at all", lambda prompt: (calls.append(prompt) or GOOD))
    assert len(calls) == 1 and clay.parse(fixed)["ok"]


def test_dotted_and_hyphenated_names_open_blocks():
    t = "module lab.msg.x\narchitecture lab.msg.Structural-Core {\nstateAuthority 03-sensor-fusion\npath a -> b\n}\nfn step-1(R_t) {\nreturn 1\n}\n"
    assert clay.parse(t)["ok"], clay.parse(t)["errors"]
