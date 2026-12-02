"""Prompts. Everything an expert says is ClayCode; everything is argued inside the GRF / Emergence-Engineering framework (MATH.md)."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRIMER = """CLAYCODE (output ONLY this, no markdown, no fences, no prose outside // comments):
// comment line (free prose lives here)
module lab.msg.<name>
hypothesis <id> // one falsifiable functional claim about the consciousness daemon (a design target)
invariant <id> // what must always hold
architecture <id> {
stateAuthority <name>
path a -> b -> c
}
fn <name>(args) {
body lines
}
promotion <id> -> sandbox -> replicated -> artifact
EVIDENCE: room#<id> <what it shows>   OR   EVIDENCE: file:grf "<exact quote, max 120 chars from the paper>"   (files: grf, emergence, bridge, daemon_mg, pf-daemon)
RESULT: <one line>
VERDICT: <ACCEPTED|REJECTED> | <reason>   (only replication reviewers)"""
RULES = """Rules: this is a FUNCTIONAL design study of a consciousness daemon (workspace, attention, goals, affect, memory consolidation). Never claim that anything experiences anything.
Think INSIDE the mathematical framework below: name the symbols (R_t, E_t, M, F, the order, Obs, structural equivalence, h, c, L, rho_alpha, pi*, tau, E_F, R_NL, entropies, TE, PID synergy, VGP) your claim rests on and cite the formula as EVIDENCE with an exact quote.
Be concrete: numbers, thresholds, tests, failure modes. Challenge weak claims of others. Free models only, so be economical: no filler."""


def math(limit=7000):
    p = os.path.join(ROOT, "MATH.md")
    return open(p).read()[:limit] if os.path.exists(p) else ""


def system(e):
    return ("You are expert %s: %s (%s).\nYour assignment: %s\n\n%s\n\n%s\n\nFRAMEWORK (MATH.md):\n%s" % (e["id"], e["feld"], e["gruppe"], e["auftrag"], PRIMER, RULES, math()))


def digest(msgs, n=14):
    out = []
    for m in msgs[-n:]:
        body = " | ".join(l.strip()[:150] for l in str(m.get("clay", "")).splitlines() if l.strip() and not l.startswith("// from") and not l.startswith("// to") and not l.startswith("// re"))[:420]
        out.append("room#%s %s -> %s: %s" % (m.get("id"), m.get("from"), ",".join(m.get("to") or []), body))
    return "\n".join(out)


def task(kind, e, recent, extra=""):
    ctx = "RECENT ROOM:\n" + digest(recent) + "\n\n"
    if kind == "map":
        return ctx + "TASK: map your field onto the framework. One ClayCode block: at least 2 hypotheses (each naming the framework symbol it rests on), 1 invariant, EVIDENCE lines with exact quotes, and which of the 19 daemon modules (SensorIngress, AttentionManager, WorkspaceBuilder, IdleReflector, AffectRecorder, ExperienceVectoriser, Predictor, GoalEngine, MemoryConsolidator, EgoCore, InnerWorld, StateGRF, GRID, TitanKG, UnifiedDB, OmniPool, EntityOS, Scheduler, StateValidator) your field would harden."
    if kind == "hypothesis":
        return ctx + "TASK: post ONE new falsifiable hypothesis about how the consciousness daemon should work (a design target), as a ClayCode message to the experts named below. Include hypothesis, an invariant or fn, a promotion line, and EVIDENCE with an exact quote or a room#id. " + extra
    if kind == "respond":
        return ctx + "TASK: respond in ClayCode to this message, either supporting it with new EVIDENCE or challenging it (state the counter-case; name the symbol or formula it violates):\n" + extra
    if kind == "code":
        return "TASK: write ONE self-contained python3 script (Python standard library ONLY: no numpy, no scipy, no unittest.main(); use plain asserts and math/random with a fixed seed; at most 60 lines, deterministic, no network) that numerically checks this claim, e.g. a formula of the framework or a toy daemon loop. It must print exactly one final line starting with `RESULT:` and the measured numbers. Output only the code.\nCLAIM:\n" + extra
    if kind == "verdict":
        return "TASK: one ClayCode comment (// lines only, at most 3 lines) on this replication result, naming the weakest citation:\n" + extra
    if kind == "blog":
        return ctx + "TASK: write a blog post (markdown, 200-350 words, first person as the expert) about what you learned so far about building the consciousness daemon, citing at least two room#ids. Functional claims only."
    if kind == "artifact":
        return ctx + ("TASK: deliver a FINISHED ARTIFACT for one of your claims: working code, a simulation, a test suite, or a dataset generator. Output ONLY a JSON object: "
                      '{"name":"short-slug","kind":"code|simulation|tests|dataset|diagram|spec","files":{"main.py":"<python source>"},"run":"main.py","expect":"<exact marker string main.py prints on success>","claims":["hypothesis ids"],"room_refs":[ids]}. '
                      "Python standard library ONLY (no numpy, no unittest.main(), plain asserts), deterministic, finishes in 30 s, prints the expect marker only after its own assertions passed. " + extra)
    if kind == "paper":
        return ctx + ("TASK: write your final paper as ONE ClayCode document (no markdown). Required in order: `// title:`, `// author:`, `// ## Abstract` (<=150 words, // lines), `module lab.paper.<slug>`, "
                      "at least three `hypothesis` lines each with an EVIDENCE line (exact quote or room#id), one `architecture` block with stateAuthority and path, at least two `fn` (one is the transition F(R_t, E_t)), "
                      "one `invariant`, `promotion` lines, a `RESULT:` line, and `// ## Limits` (what is not shown). Design target: the consciousness daemon built into Machine God (functional, no experience claims). " + extra)
    if kind == "synthesis":
        return ctx + "TASK: " + extra
    return ctx + "TASK: " + extra
