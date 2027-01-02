"""Run python3 -m tests.check_advanced from the repository root with Python 3.10+, SymPy and libngspice. Fixed test decks only."""
import ctypes as ct
import ctypes.util
import math
import sys
from .check_rc import check, value
from src.circuit_solver import audit_steps, feedback_rules, example, solve, probe, s, t, sp


def cases():
    for gain, r in [(0.5, 2), (0.25, 2), (0.5, 3)]:
        pre = solve(example(6, gain, r))["state"]
        output = solve(example(0, gain, r), "step", initial=pre)["voltage"]["out"]
        # Hand-eliminated ODE for the same circuit, independent of MNA stamps.
        g = sp.Rational(str(gain))
        start = 6/(1+g+sp.Rational(r, 4))
        den = s**2 + (1+r)*s + r + 4*(1+g)
        check(pre == {"C1": start, "L1": start/4}, "DC state")
        check(sp.cancel(output - start*(s+1+r)/den) == 0, "Laplace reference")
        wave = sp.inverse_laplace_transform(output, s, t)
        check(sp.limit(wave, t, 0, dir="+") == start, "initial voltage")
        check(sp.limit(wave.diff(t), t, 0, dir="+") == 0, "initial slope")
        check(sp.limit(output*s, s, 0) == 0, "stable final voltage")
        print("R, gain, state, V(s):", r, gain, pre, output)
        yield gain, r, wave, den


def unit():
    expected = (3*s+9)/(s**2+3*s+8)
    rules = feedback_rules()
    steps = dict(v0=0, i0=.75, offset=0, feedback=.5, output=3/(s**2+3*s+8))
    report = audit_steps(steps, rules)
    check(report == dict(v0="local_mismatch", i0="ok", offset="propagated",
                         feedback="ok", output="propagated"), "chained mistake")
    check(audit_steps({**steps, "v0":3}, rules)["offset"] == "local_mismatch", "omitted IC")
    check(audit_steps({**steps, "feedback":0}, rules)["feedback"] == "local_mismatch", "second error")
    check(audit_steps({**steps, "output":expected}, rules)["output"] == "check_reason", "lucky answer")
    check(audit_steps({"output":expected}, rules)["output"] == "need_evidence", "missing")
    print("PASS 5 step attribution cases")
    for obs, tag in [
        ({}, "need_state"), (dict(v0=6, i0=0, cap_offset=0), "dc"),
        (dict(v0=3, i0=.75), "need_equation"),
        (dict(v0=3, i0=.75, cap_offset=0), "laplace"),
        (dict(v0=3, i0=.75, cap_offset=-.75, gain=0), "control"),
        (dict(v0=3, i0=.75, cap_offset=-.75, gain=.5), "need_result"),
        (dict(v0=3, i0=.75, cap_offset=-.75, gain=.5, result=1/s), "trace"),
        (dict(v0=3, i0=.75, cap_offset=-.75, gain=.5, result=sp.factor(expected)), "consistent")]:
        check(probe(**obs)[0] == tag, tag)
    base = [("V1","a","0",2), ("R1","a","0",1), ("R2","b","0",1)]
    for name, ctrl, voltage in [("G1",["a","0"],-4), ("F1",["V1"],4),
                                 ("H1",["V1"],-4), ("E1",["a","0"],4),
                                 ("I1",[],-2)]:
        check(solve(base+[(name,"b","0",2,*ctrl)])["voltage"]["b"] == voltage, name)
    # Floating voltage source, with a resistor from each node to ground.
    check(solve([("V1","a","b",6), ("R1","a","0",1), ("R2","b","0",2)])
          ["voltage"]["b"] == -4, "supernode")
    for rows, mode, ic in [([("R1","a","b",1)],"dc",None),
                           ([("V1","a","0",2),("V2","a","0",1)],"dc",None),
                           ([("R1","a","0",1),("R2","b","c",1)],"dc",None),
                           ([("D1","a","0",1)],"dc",None),
                           (example(0),"step",{}),
                           ([("C1","a","0",1),("V1","a","0",1)],"step",{"C1":2})]:
        try:
            solve(rows,mode,initial=ic)
        except ValueError:
            continue
        raise AssertionError("expected rejection")
    print("PASS 8 question routes, 6 linear cases, 6 rejections")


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


    peak = acpeak = 0
    for gain, r, wave, den in cases():
        deck = ["Circuit MRI feedback", "V1 in 0 DC 6 AC 1 PULSE(6 0 0 1u 1u 20 40)",
                f"E1 in feed out 0 {gain}", f"R1 feed x {r}", "L1 x out 1",
                "R2 out 0 4", "C1 out 0 0.25", ".end"]
        data = (ct.c_char_p * (len(deck)+1))(*(x.encode() for x in deck), None)
        check(lib.ngSpice_Circ(data)==0, "circuit")
        run("tran 0.0005 6 0 0.0005")
        for at in [.01, .1, .3, .7, 1, 1.5, 2, 3, 5]:
            v = value(run(f"meas tran vt find v(out) at={at}"),"vt")
            err = abs(v-float(wave.subs(t,at)))
            check(err < 0.00005, (at, v, err))
            peak = max(peak, err)
        for w in [1, 3, 10]:
            freq = w/(2*math.pi)
            run(f"ac lin 1 {freq:.13g} {freq:.13g}")
            ac = run("print real(v(out)) imag(v(out))")
            h = complex(value(ac,"real(v(out))"),value(ac,"imag(v(out))"))
            ref = solve(example(1,gain,r),"ac",omega=w)["voltage"]["out"]
            check(sp.cancel(ref-4/den.subs(s,sp.I*w))==0, "AC equation")
            acpeak=max(acpeak,abs(complex(ref)-h))
            check(abs(complex(ref)-h)<1e-5,"AC")
        run("destroy all")
        run("remcirc")
    print("PASS 27 transient and 9 complex AC comparisons, max errors:",peak,acpeak)


if __name__ == "__main__":
    unit()
    if "--math-only" in sys.argv:
        list(cases())
        print("SKIP ngspice")
    else:
        simulate()
