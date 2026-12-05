"""Shared helpers: question registry, parametric variants, lessons, verification."""
import io, os, json, tempfile, contextlib, builtins, random, itertools, re
from string import Template

Q = []          # question dicts
LESSONS = {}    # day -> dict(title, md)
OUT = "What is the output of the following code?"
_REPLACED = set()


def add(v, s, text, opts=None, ans=None, exp="", code=None, t="single", run=False, inp=None,
        expect=None, mono=False, d=None):
    Q.append(dict(v=v, s=s, t=t, text=text, code=code, opts=opts, ans=ans, exp=exp,
                  run=run, inp=inp, expect=expect, mono=mono or run, d=d))

def out(v, s, code, opts, ans, exp, text=OUT, inp=None, d=None):
    add(v, s, text, opts, ans, exp, code=code, run=True, inp=inp, d=d)

def concept(v, s, text, opts, ans, exp, code=None, mono=False, d=None):
    add(v, s, text, opts, ans, exp, code=code, mono=mono, d=d)

def multi(v, s, text, opts, ans, exp, code=None, evalopts=False, mono=False, d=None):
    add(v, s, text, opts, sorted(ans), exp, code=code, t="multi", mono=mono, run=evalopts, d=d)

def gap(v, s, text, code, answers, expect, exp, d=None):
    add(v, s, text, None, answers, exp, code=code, t="gap", expect=expect, d=d)

def lesson(day, title, md):
    LESSONS[day] = dict(title=title, md=md)


def run_code(code, inp=None):
    buf = io.StringIO()
    feed = iter(inp or [])
    old_input = builtins.input
    builtins.input = lambda *a: next(feed)
    cwd = os.getcwd()
    dtmp = tempfile.mkdtemp()
    os.chdir(dtmp)
    exc = None
    try:
        with contextlib.redirect_stdout(buf):
            exec(compile(code, "<q>", "exec"), {"__name__": "__main__"})
    except BaseException as e:
        exc = type(e).__name__
    finally:
        builtins.input = old_input
        os.chdir(cwd)
    return buf.getvalue(), exc

def _norm_out(o):
    return "\n".join(l.rstrip() for l in o.rstrip().split("\n"))


def pout(v, s, code_t, params, wrong, exp, text=OUT, n=6, d=None, replaces=None, inp=None):
    """Parametric output question. code_t uses $name placeholders.
    params: dict name -> list of values. wrong: list of f(P) -> str (or value).
    exp: f(P, out) -> str. Each variant is executed; correct answer = real output."""
    if replaces:
        _REPLACED.add(replaces)
    names = list(params)
    combos = list(itertools.product(*[params[k] for k in names]))
    rnd = random.Random(hash(code_t) & 0xffff)
    rnd.shuffle(combos)
    variants, seen = [], set()
    for combo in combos:
        P = dict(zip(names, combo))
        code = Template(code_t).substitute({k: str(x) for k, x in P.items()})
        if code in seen:
            continue
        o, exc = run_code(code, inp)
        if exc and o.strip():
            continue
        right = exc if exc else _norm_out(o)
        if right == "":
            right = "Nothing is printed"
        ws = []
        for f in wrong:
            try:
                w = f(P)
            except Exception:
                continue
            w = str(w)
            if w != right and w not in ws:
                ws.append(w)
        if len(ws) < 3:
            continue
        seen.add(code)
        variants.append(dict(code=code, opts=[right] + ws[:3], ans=0, exp=exp(P, right)))
        if len(variants) >= n:
            break
    assert len(variants) >= 2, f"too few variants for:\n{code_t}"
    Q.append(dict(v=v, s=s, t="single", text=text, vars=variants, mono=True, d=d, pv=True))


def verify_and_dump(path_q, path_l):
    global Q
    Q = [q for q in Q if q.get("pv") or q.get("code") not in _REPLACED]
    errors = []
    for i, q in enumerate(Q):
        q["id"] = f"q{i+1:03d}"
        if q.get("pv"):
            q.pop("pv")
        elif q["t"] == "single" and q["run"]:
            out_, exc = run_code(q["code"], q["inp"])
            right = q["opts"][q["ans"]]
            if exc:
                ok = exc in right and not out_.strip()
                got = f"!{exc} (stdout={out_!r})"
            else:
                got = _norm_out(out_)
                ok = (right == got) or (got == "" and right == "Nothing is printed")
            if not ok:
                errors.append(f"{q['id']} d={q['d']}: expected {right!r} got {got!r}\n{q['code']}")
        elif q["t"] == "multi" and q["run"]:
            truth = sorted(k for k, o in enumerate(q["opts"]) if eval(o))
            if truth != q["ans"]:
                errors.append(f"{q['id']}: multi eval {truth} != {q['ans']}")
        elif q["t"] == "gap":
            for a in q["ans"]:
                out_, exc = run_code(q["code"].replace("___", a))
                if exc or out_.rstrip() != q["expect"]:
                    errors.append(f"{q['id']} d={q['d']}: gap {a!r} -> {out_.rstrip()!r} {exc}")
        if q.get("opts") and len(set(q["opts"])) != len(q["opts"]):
            errors.append(f"{q['id']}: duplicate options")
        for k in ("run", "inp", "expect"):
            q.pop(k, None)
        for k in ("code", "mono", "d"):
            if not q.get(k):
                q.pop(k, None)

    # lessons: run every ```python block, check "# → value" annotations against printed lines
    for day, L in LESSONS.items():
        for blk in re.findall(r"```python\n(.*?)```", L["md"], re.S):
            o, exc = run_code(blk)
            lines = o.rstrip("\n").split("\n") if o.strip() else []
            want = re.findall(r"#[ \t]*→[ \t]*(.*)$", blk, re.M)
            if exc:
                errors.append(f"lesson {day}: block raised {exc}\n{blk}")
            elif want and [w.strip() for w in want] != [l.strip() for l in lines]:
                errors.append(f"lesson {day}: annotations {want} != output {lines}\n{blk}")
    if errors:
        print("ERRORS:\n" + "\n\n".join(errors))
        raise SystemExit(1)
    json.dump(Q, open(path_q, "w"), ensure_ascii=False, separators=(",", ":"))
    import markdown
    L = {d: dict(title=x["title"], html=markdown.markdown(x["md"], extensions=["fenced_code", "tables"]))
         for d, x in sorted(LESSONS.items())}
    json.dump(L, open(path_l, "w"), ensure_ascii=False, separators=(",", ":"))
    from collections import Counter
    c = Counter()
    for q in Q:
        for ver in ("02", "03"):
            if q["v"] in ("both", ver):
                c[(ver, q["s"])] += 1
    dq = Counter(x for q in Q for x in (q.get("d") or []))
    print("total", len(Q), "variants", sum(1 for q in Q if "vars" in q), "lessons", len(LESSONS))
    print(dict(sorted(c.items())))
    print("quiz per day", dict(sorted(dq.items())))
