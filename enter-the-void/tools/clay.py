"""ClayCode for the lab: strict-enough parser (prose and markdown fail), message builder, one-shot repair.
Lines: `//` comments, constructs module / architecture{stateAuthority,path} / fn(...){...} / invariant / hypothesis / promotion a -> b -> .. / EVIDENCE: / RESULT: / VERDICT:."""
import re

ID = r"[A-Za-z0-9_][\w.\-]*"
_RULES = [
    ("module", re.compile(r"^module\s+[\w.]+\s*(//.*)?$")),
    ("hypothesis", re.compile(r"^hypothesis\s+" + ID + r"\b.*$")),
    ("invariant", re.compile(r"^invariant\s+" + ID + r"\b.*$")),
    ("promotion", re.compile(r"^promotion\s+\S.*->.*$")),
    ("evidence", re.compile(r"^EVIDENCE:\s*\S.*$")),
    ("result", re.compile(r"^RESULT:\s*\S.*$")),
    ("verdict", re.compile(r"^VERDICT:\s*\S.*$")),
]
_OPEN = {"architecture": re.compile(r"^architecture(\s+" + ID + r")?\s*\{\s*$"), "fn": re.compile(r"^fn\s+" + ID + r"\s*\(.*\)\s*(->\s*\S+\s*)?\{\s*$")}
_ARCH_IN = re.compile(r"^(stateAuthority|path)\s+\S.*$")


def parse(text):
    errors, cons, block = [], [], None
    for n, raw in enumerate((text or "").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("//"):
            continue
        if block:
            if line == "}":
                cons.append(block[0]); block = None
            elif block[0] == "architecture" and not _ARCH_IN.match(line):
                errors.append("line %d: bad architecture statement" % n)
            continue
        if line.startswith("```") or line.startswith("#") or line.startswith("**"):
            errors.append("line %d: markdown is not ClayCode" % n); continue
        for kind, rx in _OPEN.items():
            if rx.match(line):
                block = (kind, n); break
        else:
            for kind, rx in _RULES:
                if rx.match(line):
                    cons.append(kind); break
            else:
                errors.append("line %d: not ClayCode: %s" % (n, line[:50]))
    if block:
        errors.append("line %d: unclosed %s block" % (block[1], block[0]))
    if not cons:
        errors.append("no construct")
    return {"ok": not errors, "errors": errors, "constructs": cons}


def message(frm, to, re_, body):
    return "// from: %s\n// to: %s\n// re: %s\n%s\n" % (frm, to, re_, body.strip())


def strip_fences(t):
    t = re.sub(r"^```[a-z]*\n|\n```\s*$", "", (t or "").strip())
    return t.replace("```", "")


def repair(text, ask_fn):
    """ask the model ONCE to rewrite `text` as valid ClayCode; returns the (fenceless) answer"""
    p = ("Rewrite the following as a valid ClayCode block. Output ONLY ClayCode: `//` comment lines, and constructs: module a.b.c / hypothesis id // note / invariant id // note / "
         "promotion a -> b -> c / EVIDENCE: text / RESULT: text / VERDICT: text. No markdown, no fences, no prose outside // comments.\n\n" + (text or ""))
    return strip_fences(ask_fn(p))
