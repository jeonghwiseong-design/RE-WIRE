"""Reference MNA for small, trusted, normalized linear circuits, in SI units.
No OCR, netlist parser, student expression parsing or network calls.
Rows: (id, positive node, negative node, value, *control); ground = '0'.
Current points from + to -. E/G use two control nodes, F/H a V branch.
"""
import sympy as sp

s = sp.Symbol("s")
t = sp.Symbol("t", positive=True)


def number(x):
    if type(x) not in (int, float) and not isinstance(x, sp.Rational):
        raise ValueError("expected a finite SI number")
    return sp.Rational(str(x))


def solve(rows, mode="dc", *, initial=None, omega=None):
    """Return node potentials and branch currents, plus the stamped equations.
    dc: constant sources; step: constant post-switch sources; ac: real phasors.
    For a complex excitation combine two real solutions by superposition.
    """
    if mode not in ("dc", "step", "ac"):
        raise ValueError("unknown analysis")
    if not rows or len(rows) > 40:
        raise ValueError("outside prototype size limit")
    nodes, ids = set(), set()
    for name, a, b, raw, *ctrl in rows:
        if not isinstance(name, str) or not name or name in ids or a == b:
            raise ValueError("ambiguous branch")
        k = name[0]
        if k not in "RLCVIEGFH" or len(ctrl) != (2 if k in "EG" else 1 if k in "FH" else 0):
            raise ValueError("unsupported element or control")
        if not all(isinstance(n, str) and n for n in [a, b, *ctrl]):
            raise ValueError("missing node or control")
        if k in "RLC" and number(raw) <= 0:
            raise ValueError("nonpositive passive value")
        nodes.update([a, b])
        ids.add(name)
    if "0" not in nodes:
        raise ValueError("missing ground")
    storage = {k for k in ids if k[0] in "LC"}
    initial = {} if initial is None else initial
    if set(initial) != (storage if mode == "step" else set()):
        raise ValueError("provide exactly one initial voltage/current per C/L for step")
    z = {"dc": 0, "step": s, "ac": sp.I * number(omega) if mode == "ac" else None}[mode]
    if mode == "ac" and number(omega) <= 0:
        raise ValueError("expected positive angular frequency")
    v = {n: sp.Dummy("v_" + n) for n in sorted(nodes - {"0"})}
    currents = {n: sp.Dummy("i_" + n) for n in sorted(ids) if n[0] in "VLEH"}
    unknown = [*v.values(), *currents.values()]
    v["0"] = sp.S.Zero
    kcl = dict.fromkeys(nodes, sp.S.Zero)
    constraints, drops = [], {}
    for name, a, b, raw, *ctrl in rows:
        k, val = name[0], number(raw)
        u = drops[name] = v[a] - v[b]
        state = number(initial.get(name, 0))
        if k in "EG":
            if not set(ctrl) <= nodes:
                raise ValueError("missing control nodes")
            drive = val * (v[ctrl[0]] - v[ctrl[1]])
        elif k in "FH":
            if ctrl[0] not in currents or not ctrl[0].startswith("V"):
                raise ValueError("current control needs a voltage sensing branch")
            drive = val * currents[ctrl[0]]
        else:
            drive = val / s if mode == "step" else val
        if k == "R":
            i = u / val
        elif k == "C":
            i = val * (z * u - state)
        elif k in "IGF":
            i = drive
        else:
            i = currents[name]
            constraints.append(u - (val * (z * i - state) if k == "L" else drive))
        currents[name] = i
        kcl[a] += i
        kcl[b] -= i
    eq = [kcl[n] for n in v if n != "0"] + constraints
    sol = sp.linsolve(eq, unknown)
    if sol == sp.EmptySet:
        raise ValueError("inconsistent circuit")
    values = next(iter(sol))
    if any(x.free_symbols - {s} for x in values):
        raise ValueError("underdetermined circuit")
    mapping = dict(zip(unknown, values))

    def sub(x):
        return sp.cancel(x.xreplace(mapping))

    if any(sub(x) != 0 for x in eq):
        raise ValueError("equation residual")
    state = {k: sub(drops[k] if k.startswith("C") else currents[k]) for k in storage}
    if mode == "step":
        for key, x in state.items():
            if sp.limit(s*x, s, sp.oo) != number(initial[key]):
                raise ValueError("incompatible initial state or impulse")
    return {"voltage": {n: sub(x) for n, x in v.items()},
            "current": {n: sub(x) for n, x in currents.items()},
            "state": state, "equations": eq, "solution": mapping}


def example(source=6, gain=0.5, resistance=2):
    return [("V1", "in", "0", source), ("E1", "in", "feed", gain, "out", "0"),
            ("R1", "feed", "x", resistance), ("L1", "x", "out", 1),
            ("R2", "out", "0", 4), ("C1", "out", "0", 0.25)]


def probe(*, v0=None, i0=None, cap_offset=None, gain=None, result=None):
    """First local mismatch in the example's chosen solution route.
    cap_offset is the signed constant in Ic(s)=s*C*Vo(s)+offset.
    Inputs are normalized numbers and a trusted symbolic expression, never text.
    Return a question candidate, not a student verdict.
    """
    ref = solve(example())["state"]
    if v0 is None or i0 is None:
        return "need_state", "스위치 전환 직전 전압과 전류를 어느 방향으로 잡았나요?"
    if number(v0) != ref["C1"] or number(i0) != ref["L1"]:
        return "dc", "직류 정상상태에서 L과 C를 각각 어떻게 바꾸고 종속전원을 처리했나요?"
    if cap_offset is None:
        return "need_equation", "초기 전압을 어느 식이나 등가원에 반영했나요?"
    if number(cap_offset) != -number(v0)/4:
        return "laplace", "C의 전압을 미분할 때 변환식의 초기값 항은 무엇인가요?"
    if gain is None or number(gain) != number(0.5):
        return "control", "독립 전압원이 0 V일 때 E1 양단 전압은 무엇으로 정해지나요?"
    if result is None:
        return "need_result", "출력 전압의 s 영역 식을 보여 주세요."
    target = solve(example(0), "step", initial=ref)["voltage"]["out"]
    if not isinstance(result, sp.Expr) or result.free_symbols - {s}:
        return "review", "기호와 단위를 먼저 확인해 주세요."
    if sp.cancel(result-target) != 0:
        return "trace", "노드 방정식부터 최종 식까지 중간 과정을 확인할까요?"
    return "consistent", "확인한 식은 일치합니다. 다른 조건에서도 이유를 설명해 보세요."


def audit_steps(steps, rules):
    """Compare an ordered, trusted solution graph with local and global references.
    rules maps step ID to (prerequisite IDs, callable). No string evaluation.
    A missing step is not wrong. Unknown methods need their own reviewed rules.
    """
    if not steps.keys() <= rules.keys():
        raise ValueError("unmapped route: review method")
    reference, observed, report = {}, {}, {}
    for key, (parents, rule) in rules.items():
        if not set(parents) <= reference.keys():
            raise ValueError("order or cycle")
        reference[key] = rule(*(reference[k] for k in parents))
        if key not in steps:
            report[key] = "missing"
            continue
        x = steps[key]
        if not isinstance(x, sp.Expr):
            x = number(x)
        if x.free_symbols - {s} or x.has(sp.nan, sp.zoo, sp.oo, -sp.oo):
            raise ValueError("review symbolic input")
        observed[key] = x
        if not set(parents) <= observed.keys():
            report[key] = "need_evidence"
            continue
        local = rule(*(observed[k] for k in parents))
        matches = sp.cancel(x-reference[key]) == 0
        follows = sp.cancel(x-local) == 0
        report[key] = ("ok" if matches else "propagated") if follows else (
            "check_reason" if matches else "local_mismatch")
    return report


def feedback_rules(r=2, gain=0.5):
    """Route for the example, after converting all signs and units.
    iL(0-) and vC(0-) are independently checked against the DC solution.
    """
    r, gain = number(r), number(gain)
    state = solve(example(6, gain, r))["state"]
    return {
        "v0": ((), lambda: state["C1"]),
        "i0": ((), lambda: state["L1"]),
        "offset": (("v0",), lambda v: -v/4),
        "feedback": ((), lambda: gain),
        "output": (("offset", "i0", "feedback"),
                   lambda b, i, g: (i-(s+r)*b)/((s+r)*(s+1)/4+1+g))
    }
