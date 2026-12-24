"""Sumant's strong rule, 24 Dec 2026: no periods in any video or post, on screen or in the caption.
Dots that belong to something stay: web addresses (sutram.ca), verse numbers (3.33), decimals and times.
  tidy(s)     drops the period (or dots) that end a line, for anything drawn on screen
  caption(s)  rewrites a whole caption: each sentence on its own line, no periods
  found(s)    lists what is left, so a check can stop it
  python3 tools/reel/noperiods.py <script.py or caption.txt> ...   stops with a list if any period is left"""
import re
KEEP = re.compile(r"(?:[A-Za-z0-9-]+\.)+(?:ca|com|org|net|app|io)\b(?:/[\w./#-]*[\w/#-])?|\d+(?:\.\d+)+", re.I)
def _short(s):
    """short forms lose their dots and never break a line: Dr. B.V. Raman, e.g., 6 a.m."""
    s = re.sub(r"\b([ap])\.m\.\s+(?=[A-Z][a-z])", lambda m: m.group(1).upper() + "M\n", s, flags=0)
    s = re.sub(r"\b([ap])\.m\.(?=\W|$)", lambda m: m.group(1).upper() + "M", s, flags=re.I)
    s = re.sub(r"\b(?:[A-Za-z]\.){2,}(?=\W|$)", lambda m: m.group(0).replace(".", ""), s)
    s = re.sub(r"\b(Dr|Mr|Mrs|Ms|St|vs|Jr|Sr|Prof|ch|vol|etc)\.(?=\s+\S)", r"\1", s, flags=re.I)
    return re.sub(r"\b([A-HJ-Z])\.\s*(?=[A-Z][a-z])", r"\1 ", s)
def _hide(s):
    K = []; s = _short(s)
    def put(m): K.append(m.group(0)); return f"\x00{len(K)-1}\x00"
    return KEEP.sub(put, s), K
def _show(s, K): return re.sub("\x00(\\d+)\x00", lambda m: K[int(m.group(1))], s)
def tidy(s):
    if not isinstance(s, str) or ("." not in s and "…" not in s): return s
    h, K = _hide(s); h = re.sub(r"(?:\.{2,}|…)", "", h); h = re.sub(r"\.(?=[”’\"')\]]*\s*$)", "", h); return _show(h, K)
def found(s):
    h, _ = _hide(s); return [h[max(0, m.start()-24):m.end()+6].replace("\n", " / ") for m in re.finditer(r"\.|…", h)]
def caption(s):
    h, K = _hide(re.sub(r"[ ]*[।॥][०-९0-9]*[।॥]?", "", s)); out = []      # the Sanskrit full stop goes too
    for line in h.split("\n"):
        line = re.sub(r"\s*(?:\.{2,}|…)\s*", "\n", line); line = re.sub(r"\.([”’\"')\]]*)\s+", r"\1\n", line); line = re.sub(r"\.([”’\"')\]]*)$", r"\1", line); out += [x.strip() for x in line.split("\n")] if line.strip() else [""]
    return _show(re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip(), K)
def words_on_screen(path):
    """every piece of text in a script that could reach the screen: not comments, docstrings, file names or code"""
    import ast
    T = ast.parse(open(path).read()); doc = {id(n.body[0].value) for n in ast.walk(T) if isinstance(n, (ast.Module, ast.FunctionDef, ast.ClassDef)) and n.body and isinstance(n.body[0], ast.Expr) and isinstance(n.body[0].value, ast.Constant)}
    return [(n.lineno, n.value) for n in ast.walk(T) if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in doc and re.search(r"[A-Za-z’”\"')\]]\.(\s|$|[\"”’<])|\.\.\.|…|।|॥", n.value)]
if __name__ == "__main__":
    import sys
    bad = 0
    for f in sys.argv[1:]:
        L = words_on_screen(f) if f.endswith(".py") else [(0, x) for x in found(open(f).read())]
        L = [(a, b) for a, b in L if not (f.endswith(".py") and not found(b) and "।" not in b and "॥" not in b)]
        print(f, "OK" if not L else "PERIODS LEFT:"); bad += len(L)
        for a, b in L: print("   ", a or "", repr(b)[:140])
    sys.exit(1 if bad else 0)
