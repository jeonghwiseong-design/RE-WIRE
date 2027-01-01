"""Developer check for the Circuit MRI divider. No student input, API or network."""
import ctypes as ct
import ctypes.util
import re
import sys
from math import atan2, degrees, exp, isclose, pi


def check(ok, label):
    if not ok:
        raise AssertionError(label)


def reference(r1):
    # R1 in kohm, R2 = 1 kohm, C = 1 uF, 0 to 5 V step.
    tau_ms = r1 / (1 + r1)
    gain = 1 / (1 + r1)
    return tau_ms, 5 * gain, 1000 / (2 * pi * tau_ms)


def simulate():
    lib = ct.CDLL(ct.util.find_library("ngspice") or "libngspice.so.0")
    lines = []

    @ct.CFUNCTYPE(ct.c_int, ct.c_char_p, ct.c_int, ct.c_void_p)
    def capture(msg, ident, user):
        lines.append(msg.decode(errors="replace"))
        return 0

    lib.ngSpice_Init.argtypes = [ct.c_void_p] * 7
    lib.ngSpice_Command.argtypes = [ct.c_char_p]
    lib.ngSpice_Circ.argtypes = [ct.POINTER(ct.c_char_p)]
    check(lib.ngSpice_Init(capture, None, None, None, None, None, None) == 0, "init")
    for line in lines:
        if "ngspice-" in line or "stderr" in line:
            print(line)

    def run(cmd):
        lines.clear()
        check(lib.ngSpice_Command(cmd.encode()) == 0, cmd)
        return "\n".join(lines)

    for r1 in (1, 2, 3):
        tau, final, fc = reference(r1)
        deck = ["Circuit MRI RC", "V1 in 0 DC 0 AC 1 PULSE(0 5 0 1n 1n 1 2)",
                f"R1 in out {r1}k", "R2 out 0 1k", "C1 out 0 1u", ".end"]
        data = (ct.c_char_p * (len(deck) + 1))(*(s.encode() for s in deck), None)
        check(lib.ngSpice_Circ(data) == 0, "circuit")
        run("tran 0.5u 15m")
        transient = run(f"meas tran vt find v(out) at={tau/1000:.12g}")
        settled = run("meas tran vend find v(out) at=0.014")
        run(f"ac lin 1 {fc:.12g} {fc:.12g}")
        ac = run("print real(v(out)) imag(v(out))")
        vt = value(transient, "vt")
        vend = value(settled, "vend")
        h = complex(value(ac, "real(v(out))"), value(ac, "imag(v(out))"))
        phase = degrees(atan2(h.imag, h.real))
        check(isclose(vt, final * (1 - exp(-1)), abs_tol=1e-4), "V(tau)")
        check(isclose(vend, final, abs_tol=1e-4), "V(14ms)")
        check(isclose(abs(h), final / 5 / 2**0.5, abs_tol=1e-5), "gain")
        check(abs(phase + 45) < 0.01, "phase")
        print(f"PASS R1={r1}k tau={tau:.5f}ms V(tau)={vt:.6f}V "
              f"V(14ms)={vend:.6f}V fc={fc:.3f}Hz gain={abs(h):.6f} phase={phase:.3f}")
        run("destroy all")
        run("remcirc")


def value(output, name):
    match = re.search(r"(?m)^(?:stdout )?" + re.escape(name) + r"\s*=\s*([-+.eE0-9]+)", output)
    check(match, output)
    return float(match[1])


def decide(prior, likelihood, evidence, contradicted=False):
    """Synthetic binary example. Each ID represents one independent observation."""
    odds = prior / (1 - prior)
    ids = set(evidence)
    for _ in ids:
        odds *= likelihood / (1 - likelihood)
    p = odds / (1 + odds)
    return p, len(ids) >= 2 and not contradicted and p >= 0.8 - 1e-12


def first_question(resistance_ohm=None, seconds=None, shorted=None, verified=True):
    """QA-01 reference for the original divider and the reported answer 2 ms only."""
    if not verified:
        return "hold"
    if seconds == .0005:
        return "check_steps" if resistance_ohm not in (None, 500) else "units_or_copy"
    if resistance_ohm == 2000:
        return "nodes" if shorted is True else "source"
    return "intermediate_step"


def cases():
    check(first_question() == "intermediate_step", "answer alone")
    check(first_question(2000) == "source", "source unknown")
    check(first_question(2000, shorted=True) == "nodes", "already shorted")
    check(first_question(500, .0005) == "units_or_copy", "conversion")
    check(first_question(2000, .0005) == "check_steps", "conflicting evidence")
    check(first_question(2000, verified=False) == "hold", "technical hold")
    print("PASS QA-01: six reference branches, not AI accuracy")


def sensitivity():
    # All values are assumptions, not empirical estimates of student performance.
    check(not decide(.7, .9, ["A", "A"])[1], "duplicate observation")
    check(not decide(.7, .9, ["A", "B"], True)[1], "direct counterevidence")
    check(isclose(decide(.5, .8, ["A"])[0], .8), "Bayes update")
    grid = [decide(p, q, ["A", "B"]) for p in (.3, .5, .7) for q in (.7, .8, .9)]
    scores = [p for p, _ in grid]
    yes = sum(ok for _, ok in grid)
    print(f"Sensitivity: {min(scores):.4f}..{max(scores):.4f}, {yes}/9 above threshold")
    check(yes == 8, "sensitivity regression")
    print("REVIEW: decision changes with assumptions. Do not auto-confirm.")


if __name__ == "__main__":
    cases()
    sensitivity()
    if "--math-only" in sys.argv:
        print("SKIP ngspice: no circuit validation")
    else:
        simulate()

