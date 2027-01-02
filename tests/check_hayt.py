"""Hayt 9e: manually normalized numeric checks, not OCR or grading.
Run python3 -m tests.check_hayt. No scans, problem texts or answer manual.
"""
import math
import cmath
import sys
import ctypes as ct
import ctypes.util
from src.circuit_solver import sp, s, t, solve, audit_steps
from .check_rc import check, value


def near(x, y, tol):
    check(abs(float(x) - y) <= tol, (x, y, tol))


def same(x, y):
    check(sp.cancel(x-y) == 0, (x, y))


def step(rows, initial):
    return solve(rows, "step", initial=initial)


def at(expr, seconds):
    return float(sp.inverse_laplace_transform(expr, s, t).subs(t, seconds))


def practice():
    # 5.9. Sense the controlling current without changing the branch.
    net = [('Vtest','p','0',1),('R1','p','n',5),('R2','n','x',30),
           ('Vx','x','0',0),('R3','n','y',10),('H1','y','0',20,'Vx')]
    current = -solve(net)['current']['Vtest']
    same(current, sp.Rational(1,20))
    print('5.9 Rth', 1/current)

    # 6.2. Equal resistors normalized to unity. Ideal linear limit of finite gain.
    def amplifier(a,b,g):
        return solve([('V1','a','0',a),('V2','b','0',b),('R1','a','m',1),
                      ('R2','m','v',1),('R3','b','p',1),('R4','p','0',1),
                      ('E1','v','0',g,'p','m'),('RL','v','0',1)])['voltage']['v']
    g=sp.Symbol('g',positive=True)
    for a,b in [(1,0),(0,1)]:
        v=sp.Symbol('v', real=True)
        y=sp.solve(sp.Eq(v,g*(b-a-v)/2),v)[0]
        same(sp.limit(y,g,sp.oo), b-a)
        for gain in (10,1000):
            same(amplifier(a,b,gain),y.subs(g,gain))
    print('6.2 ideal basis gains -1, +1')

    # 8.13. Closed switch represented by zero volts; remove it after switching.
    rl=[('I','0','a',.01),('R1','a','0',60),('L','a','b',.1),('R2','b','0',40)]
    pre=solve(rl+[('Vsw','a','0',0)])
    i=step(rl,pre['state'])['current']['R1']
    same(pre['current']['R1'],0)
    same(sp.limit(s*i,s,sp.oo),sp.Rational(1,100))
    same(sp.limit(s*i,s,0),sp.Rational(1,250))
    near(at(i,.0015)*1000,5.34,.005)
    print('8.13 mA',at(i,.0015)*1000)

    # 9.9 and 9.10: pre-switch DC, nonzero stored energy and different damping.
    for tag, passive, src, before, after, i0, v0, final, sec, sample in [
        ('9.9',[('R','a','b',20),('L','b','0',.001),('C','a','0',.00001)],
         ('I','0','a'),10,-20,10,200,-20,.0001,2.07),
        ('9.10',[('L','a','b',15.625),('R','b','0',50),('C','b','0',.001)],
         ('V','a','0'),10,30,.2,10,.6,.1,.319)]:
        ic=solve(passive+[(*src,before)])['state']
        y=step(passive+[(*src,after)],ic)
        il=y['current']['L']
        near(ic['L'],i0,1e-12)
        near(ic['C'],v0,1e-12)
        near(sp.limit(s*y['state']['C'],s,sp.oo),v0,1e-12)
        near(sp.limit(s*il,s,0),final,1e-12)
        near(at(il,sec),sample,.005 if tag=='9.9' else .0005)
        print(tag,'A',at(il,sec))

    # 11.4. Peak phasors. Normalize omega to one, preserving both reactances.
    def ac(a,b):
        return solve([('V1','a','0',a),('V2','b','0',b),('L','a','v',45),
                      ('C','v','b',.01),('R','v','0',2)],'ac',omega=1)['current']
    left,right=ac(1,0),ac(0,1)
    u=10*cmath.exp(1j*math.radians(50))
    currents={k:complex(left[k])*u+complex(right[k])*5 for k in left}
    power=[abs(currents['R'])**2*1000,-500*(u*currents['V1'].conjugate()).real,
           -2500*currents['V2'].real]
    for x,y in zip(power,[37.6,42,-4.4]):
        near(x,y,.05)
    near(power[0],sum(power[1:]),1e-10)
    print('11.4 mW',power)

    # 14.17. Distinguish the output node from the voltage across C.
    def two_sources(u):
        return [('V1','a','0',u),('V2','b','0',u),('C','a','v',.5),
                ('L','b','v',4),('R','v','0',1)]
    ic=solve(two_sources(1))['state']
    out=step(two_sources(5),ic)['voltage']['v']
    same(out,5/s-16/(2*s*s+4*s+1))
    rates=sorted(float(x) for x in sp.solve(2*s*s+4*s+1,s))
    near(rates[0],-1.707,.0005)
    near(rates[1],-.2929,.00005)
    near(8/(rates[1]-rates[0]),5.657,.0005)
    print('14.17 V(s)',out,ic)
    # Same incorrect result when i0 is wrong or the transform omits L*i0.
    rules={'i0':((),lambda:ic['L']), 'term':(('i0',),lambda i:4*i),
           'out':(('term',),lambda k:(10*s*s+k*s+5)/(s*(2*s*s+4*s+1)))}
    wrong=rules['out'][1](0)
    for initial,term,expected in [(0,0,'propagated'),(1,0,'local_mismatch')]:
        labels=audit_steps(dict(i0=initial,term=term,out=wrong),rules)
        check(labels['term']==expected and labels['out']=='propagated',labels)
    check(audit_steps(dict(i0=1,term=4,out=out),rules)['out']=='ok','correct route')
    check(audit_steps(dict(out=wrong),rules)['out']=='need_evidence','answer only')

    # 15.8. Extract the poles of the parallel one-port impedance.
    z=step([('I','0','p',1),('R','p','0',8000),('L','p','0',.05),
            ('C','p','0',8e-8)],{'L':0,'C':0})['voltage']['p']*s
    pole=complex(sp.solve(sp.denom(sp.cancel(z)),s)[0])
    alpha=-pole.real
    w=abs(pole)
    vals=[w/1000,w/(2*alpha),abs(pole.imag)/1000,alpha,alpha/w]
    for x,y,tol in zip(vals,[15.811,10.12,15.792,781,.0494],[.0005,.005,.0005,.5,.00005]):
        near(x,y,tol)
    print('15.8',vals)


def end_problems():
    # 14.63. Zero-state ramp response is the step response divided by s.
    net=[('V','a','0',14),('R','a','b',100),('C1','b','c',.0006),
         ('C2','c','v',.0005),('L','v','0',.002),
         ('G1','v','c',5,'v','0'),('G2','0','c',3,'v','0')]
    x=sp.cancel(step(net,{'C1':0,'C2':0,'L':0})['voltage']['v']/s)
    # Independent KCL elimination: intermediate potential and input current per V2.
    mid=1+(5+500/s)*2000/s
    same(x,14/s**2/(mid+(100+5000/(3*s))*(500/s-3)))
    lo,hi=sorted(sp.solve(sp.denom(x),s))
    check(lo<0<hi,'unstable pole')
    wave=42*(sp.exp(lo*t)-sp.exp(hi*t))/(897*(hi-lo))
    same(sp.laplace_transform(wave,t,s,noconds=True),x)
    print('14.63 poles',lo.evalf(),hi.evalf(),'V',*[wave.subs(t,u).evalf(9)
          for u in [sp.Rational(1,1000),sp.Rational(1,10),10]])

    # 14.67. Remove load and inject unit step current for test impedance.
    passive=[('R1','a','0',3.5),('R2','a','b',3),('L','b','0',5)]
    z=sp.cancel(s*step(passive+[('It','0','b',1)],{'L':0})['voltage']['b'])
    il=step(passive+[('I','0','a',5),('R3','b','0',10)],{'L':0})['current']['L']
    # Independent current division after reducing the source side to Thevenin.
    same(z,1/(1/(5*s)+sp.Rational(2,13)))
    same(il,sp.Rational(35,2)/s/(sp.Rational(13,2)+5*s*(1+sp.Rational(13,20))))
    print('14.67 Z and I',z,il)
    return wave,sp.inverse_laplace_transform(il,s,t)


def simulate(wave,il):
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


    for num,deck,measure,expr,points,cmd in [
        (63,['V1 a 0 PWL(0 0 1 14)','R1 a b 100','C1 b c 600u','C2 c v 500u',
             'L1 v 0 2m','G1 v c v 0 5','G2 0 c v 0 3'],
         'v(v)',wave,[.001,.01,.1],'tran 1u 0.101 0 1u'),
        (67,['I1 0 a PULSE(0 5 0 1n 1n 50 100)','R1 a 0 3.5','R2 a b 3',
             'L1 b 0 5','R3 b 0 10'],'i(L1)',il,[.1,1,5],'tran 0.0001 5.01 0 0.0001')]:
        deck=['Hayt check',*deck,'.options reltol=1e-8 abstol=1e-13 vntol=1e-12','.end']
        data=(ct.c_char_p*(len(deck)+1))(*(x.encode() for x in deck),None)
        check(lib.ngSpice_Circ(data)==0,'deck')
        run(cmd)
        for at_s in points:
            actual=value(run(f'meas tran actual find {measure} at={at_s}'),'actual')
            ref=float(expr.subs(t,at_s))
            print(num,at_s,actual,ref)
            check(math.isclose(actual,ref,rel_tol=1e-4,abs_tol=1e-10),'spice mismatch')
        run('destroy all')
        run('remcirc')


if __name__=='__main__':
    practice()
    waves=end_problems()
    if '--math-only' not in sys.argv:
        simulate(*waves)
    else:
        print('SKIP ngspice')
