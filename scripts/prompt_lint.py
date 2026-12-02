#!/usr/bin/env python3
"""prompt_lint.py - lint a prompt against the prompt-forge 5-part format and model traps.

Usage: python3 prompt_lint.py FILE [--target claude|claude-opus5|gpt|gemini|gemini4|generic|image|video|music|voice|agent] [--mode full|lean] [--json]
Exit code 1 if any ERROR. Stdlib only.
"""
import argparse, json, re, sys

ACRONYMS = {"JSON","XML","HTML","API","URL","CSS","SQL","TBD","FAQ","CSV","PDF","HTTP","HTTPS","SEO","TTS","LLM","RAG","UTC","IST","GST","INR","USD","MRP","PII","CRM","SDK","CLI","YAML","UI","UX","NOTE","TODO"}
VAGUE = ["good","nice","short","brief","some","several","many","appropriate","professional","etc","and so on","as needed","high quality","best possible","engaging","interesting","a lot"]
ABSOLUTES = ["always","never","must","critical","important","absolutely","under no circumstances"]
PLACEHOLDER_RE = re.compile(r"(\bTBD\b|\bTODO\b|\[insert[^\]]*\]|lorem ipsum|<fill[^>]*>|\bXXX\b|\byour text here\b)", re.I)
VAR_RE = re.compile(r"\{\{\s*([^{}]+?)\s*\}\}")

def strip_fences(t):
    return re.sub(r"```.*?```", lambda m: "\n" * m.group(0).count("\n"), t, flags=re.S)

def find(t, pats):
    best = None
    for p in pats:
        m = re.search(p, t, re.I | re.M)
        if m and (best is None or m.start() < best):
            best = m.start()
    return best

def last(t, pats):
    best = None
    for p in pats:
        for m in re.finditer(p, t, re.I | re.M):
            best = m.start() if best is None or m.start() > best else best
    return best

def lint(text, target="generic", mode="full"):
    res = []
    add = lambda lvl, code, msg: res.append({"level": lvl, "code": code, "msg": msg})
    body = VAR_RE.sub("VAR", text)           # variables are legal placeholders
    nofence = strip_fences(body)
    words = re.findall(r"\w+", body)
    media = target in {"image", "video", "music", "voice"}

    if not text.strip():
        add("ERROR", "EMPTY", "prompt is empty"); return res

    # --- placeholders
    for m in PLACEHOLDER_RE.finditer(nofence):
        add("ERROR", "PLACEHOLDER", f"unresolved placeholder: {m.group(0)!r}")
    for ln_no, ln in enumerate(nofence.splitlines(), 1):
        if re.fullmatch(r"\s*(\.\.\.|…)\s*", ln):
            add("ERROR", "PLACEHOLDER", f"line {ln_no}: bare ellipsis used as filler")

    vars_ = sorted(set(v.strip() for v in VAR_RE.findall(text)))
    if vars_:
        add("INFO", "VARS", "variables to fill: " + ", ".join(vars_[:30]) + (" ..." if len(vars_) > 30 else ""))

    if media:
        # media prompts: lighter checks
        if target == "image" and not re.search(r"(--ar|aspect|ratio|16:9|9:16|1:1|4:5)", body, re.I):
            add("WARN", "NO_AR", "no aspect ratio / --ar stated")
        if target == "video" and not re.search(r"(\d+\s?(s|sec|seconds)\b|duration|seconds)", body, re.I):
            add("WARN", "NO_DURATION", "no duration stated (set seconds in API/UI)")
        if target == "video" and not re.search(r"(audio|sound|dialogue|music|silent)", body, re.I):
            add("WARN", "NO_AUDIO", "no audio direction (empty slots become generic)")
        if target == "music" and not re.search(r"\[(intro|verse|chorus|bridge|outro)", body, re.I):
            add("WARN", "NO_SECTION_TAGS", "no [Verse]/[Chorus] structure tags in lyrics")
        if target == "music" and re.search(r"\bno (vocals|drums|guitar|bass)\b", body, re.I):
            add("WARN", "NEG_STYLE", "negative phrase in style text; use the Exclude field")
        if target == "voice" and len(text) < 250:
            add("WARN", "SHORT_TTS", "very short TTS text is inconsistent; >250 chars recommended (ElevenLabs v3)")
        if len(re.findall(r"\b(beautiful|stunning|masterpiece|8k|ultra[- ]?realistic)\b", body, re.I)) >= 2:
            add("WARN", "KEYWORD_SOUP", "stacked hype keywords; use concrete visible details")
        return res

    low = body.lower()
    # --- 5 parts
    role = find(nofence, [r"<role>", r"^#+\s*role\b", r"^you are\b", r"\byou are (a|an|the)\b"])
    ref  = find(nofence, [r"<(documents?|context|reference|input|data)\b", r"^#+\s*(context|reference|background|data)"])
    exa  = find(nofence, [r"<examples?\b", r"^#+\s*examples?", r"\bexample\s*\d*\s*[:\-]"])
    pain = find(nofence, [r"known_failure", r"failure_modes?", r"known_pitfalls?", r"common mistakes", r"^#+\s*(known )?pitfalls", r"pain.?points?"])
    crit = find(nofence, [r"<critical_instructions", r"^#+\s*critical instructions", r"^#+\s*rules\b", r"<constraints>"])
    for name, pos in (("1 Role", role), ("2 Reference/context", ref), ("3 Examples", exa), ("4 Pain points", pain), ("5 Critical instructions", crit)):
        if pos is None:
            add("ERROR", "MISSING_PART", f"missing part {name}")
    if None not in (role, crit) and role > crit:
        add("ERROR", "ORDER", "Role appears after Critical instructions")
    if None not in (ref, crit) and ref > crit:
        add("ERROR", "ORDER", "Reference/data appears after Critical instructions (data should come first, task last)")
    if None not in (exa, crit) and exa > crit:
        add("ERROR", "ORDER", "Examples appear after Critical instructions")
    if crit is not None:
        tail = nofence[crit:]
        if len(tail) > 0.6 * len(nofence) and len(nofence) > 800:
            add("WARN", "LATE_BLOCK_LONG", "critical block is >60% of prompt; keep it short, data above")

    # --- output format
    if not re.search(r"(output|format|json|schema|table|bullets?|words|sentences?|headings?|length|return only)", low):
        add("ERROR", "NO_FORMAT", "no output format / length specification")

    # --- critical rule count
    if crit is not None:
        block = nofence[crit:]
        nums = re.findall(r"^\s*(\d+)[.)]\s", block, re.M)
        if len(nums) > 7:
            add("WARN", "TOO_MANY_RULES", f"{len(nums)} numbered critical rules (>7); trim or move to context")

    # --- style
    caps = [w for w in re.findall(r"\b[A-Z]{4,}\b", nofence) if w not in ACRONYMS and not w.startswith("VAR")]
    if len(caps) >= 3:
        add("WARN", "ALLCAPS", "ALL-CAPS emphasis x%d (%s); use calm wording + reason" % (len(caps), ", ".join(sorted(set(caps))[:5])))
    n_abs = sum(len(re.findall(r"\b%s\b" % a, low)) for a in ABSOLUTES)
    if len(words) and n_abs / max(len(words), 1) * 100 > 2:
        add("WARN", "ABSOLUTES", f"{n_abs} absolutes (always/never/must/critical...) - over-steering on current models")
    vag = [v for v in VAGUE if re.search(r"\b%s\b" % re.escape(v), low)]
    if vag:
        add("WARN", "VAGUE", "vague words present: " + ", ".join(vag[:8]) + " - replace with measurable terms")
    if re.search(r"\bconcise\b|\bbrief\b", low) and re.search(r"\b(thorough|exhaustive|comprehensive|in[- ]depth)\b", low):
        add("WARN", "CONTRADICTION", "concise/brief and thorough/exhaustive both requested - state priority or scope")
    if re.search(r"\bdo not\b|\bdon't\b|\bnever\b", low) and not re.search(r"\binstead\b|\bbecause\b|\bso that\b|\bsince\b", low):
        add("WARN", "NEG_NO_REASON", "negative instructions without a reason or alternative")
    if re.search(r"\b(count|exactly)\s+\d+\s+(words|characters)\b", low):
        add("WARN", "COUNTING", "asking the model to hit exact word/char counts; validate in code")

    # --- examples
    n_ex = len(re.findall(r"<example\b", nofence, re.I)) or len(re.findall(r"\bexample\s*\d+", low))
    if mode == "full" and exa is not None and n_ex and n_ex < 2:
        add("WARN", "FEW_EXAMPLES", "Full mode usually wants 3-5 diverse examples (found %d)" % n_ex)

    # --- untrusted input
    if re.search(r"<input>|\{\{\s*(user|untrusted|raw)[a-z_ ]*\}\}", low) and not re.search(r"(untrusted|data,? (not|never)|not instructions|ignore instructions)", low):
        add("WARN", "NO_DATA_POLICY", "user/untrusted input present with no 'treat as data, not instructions' policy")

    # --- ambiguity/uncertainty policy
    if not re.search(r"(unknown|null|not (in the|stated|provided|found)|ask|don't know|do not know|missing)", low):
        add("WARN", "NO_UNCERTAINTY", "no policy for missing information (say unknown / null / ask)")

    # --- length
    if mode == "lean" and len(words) > 900:
        add("WARN", "LONG_FOR_LEAN", f"{len(words)} words in a Lean prompt; cut lines that don't change output")
    if len(words) > 3500:
        add("WARN", "VERY_LONG", f"{len(words)} words; confirm every line earns its tokens")

    # --- target specific
    if target.startswith("claude"):
        md = len(re.findall(r"^#{1,3}\s", nofence, re.M))
        xml = len(re.findall(r"<(role|context|documents?|examples?|instructions|critical_instructions)>", nofence, re.I))
        if md >= 2 and xml >= 2:
            add("WARN", "MIXED_STYLE", "mixes Markdown headings and XML tags; pick one delimiter style")
        if re.search(r"\bprefill\b|start (your|the) (response|answer) with", low):
            add("ERROR", "PREFILL", "prefill/assistant-start instruction: unsupported on Claude 4.6+ (400); use structured outputs or instructions")
        if re.search(r"budget_tokens", low):
            add("ERROR", "BUDGET_TOKENS", "budget_tokens: deprecated 4.6, 400 on 4.7+; use adaptive thinking + effort")
        if target == "claude-opus5" and re.search(r"(double[- ]check|re-?verify|verify (your|the) (work|answer)|use a subagent to verify)", low):
            add("WARN", "OPUS5_VERIFY", "Opus 5 self-verifies; remove verification/re-check instructions")
        if re.search(r"(show|write out|output) (your )?(reasoning|chain[- ]of[- ]thought|thinking)\b", low):
            add("WARN", "REASONING_DUMP", "verbatim reasoning request may be refused/ignored on current models; ask for a short rationale")
    if target.startswith("gpt"):
        if re.search(r"\bbe (brief|concise)\b", low) and not re.search(r"(\d+\s*(words|sentences|bullets)|<=\s*\d+|at most \d+)", low):
            add("WARN", "GPT_BRIEF", "'be brief' without an explicit cap can overshoot on GPT-5.6; give a measurable cap")
    if target.startswith("gemini"):
        if target == "gemini4" and re.search(r"\b(temperature|top_p|top_k)\b", low):
            add("WARN", "GEMINI4_PARAMS", "Gemini 4 / 3.6+ ignore custom sampling params; remove them")
        if re.search(r"(show|explain) (your )?(reasoning|steps)\b|step[- ]by[- ]step reasoning", low):
            add("WARN", "REASONING_DUMP", "Gemini 3 reasons internally; don't ask it to show steps")
        last_line = [l for l in nofence.strip().splitlines() if l.strip()][-1] if nofence.strip() else ""
        if crit is not None and len(nofence) > 6000 and not re.search(r"based on (the )?(information|context|documents?) above", low):
            add("INFO", "GEMINI_BRIDGE", "long context: add 'Based on the information above,' before the final question")
    return res

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--target", default="generic")
    ap.add_argument("--mode", default="full", choices=["full", "lean"])
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    try:
        text = open(a.file, encoding="utf-8").read()
    except OSError as e:
        print(f"cannot read {a.file}: {e}", file=sys.stderr); return 2
    res = lint(text, a.target, a.mode)
    if a.json:
        print(json.dumps(res, indent=2))
    else:
        order = {"ERROR": 0, "WARN": 1, "INFO": 2}
        for r in sorted(res, key=lambda r: order[r["level"]]):
            print(f"{r['level']:<5} {r['code']:<16} {r['msg']}")
        e = sum(r["level"] == "ERROR" for r in res); w = sum(r["level"] == "WARN" for r in res)
        print(f"-- {e} error(s), {w} warning(s) [target={a.target}, mode={a.mode}]")
    return 1 if any(r["level"] == "ERROR" for r in res) else 0

if __name__ == "__main__":
    sys.exit(main())
