#!/usr/bin/env python3
"""Check the numbers and code outputs used in the worked dialogues and question ladders.

Run from the repository root:  python3 evals/verify_examples.py

Needs sympy. gcc and javac are optional: checks that need them are reported as SKIPPED
if the tool is missing, never as passed.
Exit code 0 only if no check FAILED.
"""
import math
import os
import shutil
import subprocess
import sys
import tempfile
from fractions import Fraction

import sympy as sp

results = []  # (status, name, detail)


def record(ok, name, detail=""):
    results.append(("PASS" if ok else "FAIL", name, detail))


def skip(name, why):
    results.append(("SKIPPED", name, why))


def close(a, b, tol=1e-6):
    return abs(a - b) <= tol


x, t, n = sp.symbols("x t n")

# ---------------------------------------------------------------- calculus
# Dialogue: derivative as a rate, x^2 at x=1
dq = lambda h: ((1 + h) ** 2 - 1) / h
record(close(dq(0.1), 2.1) and close(dq(0.01), 2.01), "calc: difference quotients of x^2 at 1 (2.1, 2.01)")

# Dialogue: substitution
F = sp.integrate(x * sp.cos(x**2), x)
record(sp.simplify(F - sp.sin(x**2) / 2) == 0, "calc: integral x cos(x^2) = sin(x^2)/2 + C")

# Dialogue: series n!/n^n  (ratio limit 1/e and bound by 2^(-floor(n/2)))
ratio = sp.limit(((n + 1) ** n) ** -1 * n**n * 1, n, sp.oo) if False else sp.limit((n / (n + 1)) ** n, n, sp.oo)
record(sp.simplify(ratio - 1 / sp.E) == 0, "calc: ratio limit for n!/n^n is 1/e")
bound_ok = all(
    Fraction(math.factorial(k), k**k) <= Fraction(1, 2 ** (k // 2)) for k in range(1, 60)
)
record(bound_ok, "calc: n!/n^n <= 2^(-floor(n/2)) for n = 1..59 (finite check, not a proof)")

# Dialogue: d/dx sin(3x)
record(sp.simplify(sp.diff(sp.sin(3 * x), x) - 3 * sp.cos(3 * x)) == 0, "calc: d/dx sin(3x) = 3 cos(3x)")

# Ladder keys
record(sp.simplify(sp.diff(x**3 * sp.exp(2 * x), x) - sp.exp(2 * x) * (3 * x**2 + 2 * x**3)) == 0,
       "calc ladder: d/dx x^3 e^(2x)")
r = sp.symbols("r")
# circle area rate with dr/dt = 2 cm/s at r = 5 cm
record(sp.simplify(2 * sp.pi * 5 * 2 - 20 * sp.pi) == 0, "calc ladder: circle area rate 20 pi cm^2/s (r=5, dr/dt=2)")
f = x**3 - 3 * x
vals = {p: f.subs(x, p) for p in (-2, -1, 1, 3)}
record(vals[3] == 18 and vals[-2] == -2 and vals[1] == -2 and vals[-1] == 2,
       "calc ladder: extrema of x^3-3x on [-2,3]: max 18 at x=3, min -2 at x=-2 and x=1")
# Sum 1/(n ln n) diverges: integral test, antiderivative ln(ln x)
record(sp.simplify(sp.diff(sp.log(sp.log(x)), x) - 1 / (x * sp.log(x))) == 0 and
       sp.limit(sp.log(sp.log(x)), x, sp.oo) == sp.oo,
       "calc ladder: integral of 1/(x ln x) = ln ln x -> infinity, so the series diverges")

# Dialogue: related rates ladder 5 m, base 3 m moving 0.5 m/s
y = math.sqrt(5**2 - 3**2)
dydt = -(3 / y) * 0.5
record(close(y, 4) and close(dydt, -0.375), "calc: ladder related rates dy/dt = -0.375 m/s")

# Dialogue: harmonic series divergence (partial sums grow like ln n)
H = sum(1 / k for k in range(1, 100001))
record(H > math.log(100000), "calc: harmonic partial sum exceeds ln n (illustration of divergence)")

# Ultra Artifact Demo (skills/learning-coach-core/examples/calculus-ultra-artifact.json)
f_demo = x**2 * sp.sin(x)
df_demo = sp.diff(f_demo, x)
record(sp.simplify(df_demo - (2 * x * sp.sin(x) + x**2 * sp.cos(x))) == 0,
       "ultra demo: d/dx(x^2 sin x) = 2x sin x + x^2 cos x")
record(sp.simplify(df_demo.subs(x, sp.pi) + sp.pi**2) == 0 and close(float(df_demo.subs(x, sp.pi)), -9.8696, 1e-3),
       "ultra demo: y'(pi) = -pi^2 approx -9.8696")
record(close(float(f_demo.subs(x, 1)), 0.8415, 1e-3) and close(float(df_demo.subs(x, 1)), 2.2232, 1e-3),
       "ultra demo: y(1) approx 0.8415, y'(1) approx 2.2232")
df_q2 = sp.diff(x * sp.cos(x), x)
record(sp.simplify(df_q2.subs(x, sp.pi / 2) + sp.pi / 2) == 0,
       "ultra demo quiz Q2: d/dx(x cos x) at pi/2 is -pi/2")
record((-1) * 5 + 3 * 4 == 7, "ultra demo quiz Q3: (fg)'(2) = (-1)(5) + (3)(4) = 7")

# ---------------------------------------------------------------- core physics dialogue
g = 9.8
record(close(g * math.sin(math.radians(30)), 4.9), "core: 5 kg on frictionless 30 deg incline a = 4.9 m/s^2")
a_twin = g * (math.sin(math.radians(40)) - 0.2 * math.cos(math.radians(40)))
record(close(a_twin, 4.8, 0.05), f"core: twin 2 kg, 40 deg, mu_k 0.2 gives a = {a_twin:.3f} (about 4.8)")

# ---------------------------------------------------------------- linear algebra
A = sp.Matrix([[2, 1], [1, 2]])
ev = A.eigenvects()
record(sorted(e[0] for e in ev) == [1, 3], "linalg: eigenvalues of [[2,1],[1,2]] are 1 and 3")
record(A * sp.Matrix([1, 1]) == 3 * sp.Matrix([1, 1]) and A * sp.Matrix([1, -1]) == sp.Matrix([1, -1]),
       "linalg: eigenvectors (1,1) for 3 and (1,-1) for 1")
B = sp.Matrix([[1, 2], [2, 4]])
ns = B.nullspace()
record(len(ns) == 1 and B * sp.Matrix([-2, 1]) == sp.zeros(2, 1) and B.rank() == 1,
       "linalg: null space of [[1,2],[2,4]] spanned by (-2,1), rank 1")
record(B * sp.Matrix([1, 2]) == sp.Matrix([5, 10]), "linalg: B (1,2) = (5,10), not in null space")
record(sorted(B.eigenvals().keys()) == [0, 5], "linalg: eigenvalues of [[1,2],[2,4]] are 0 and 5")
S = sp.Matrix([[1, 1], [0, 1]])
record(not S.is_diagonalizable(), "linalg ladder: [[1,1],[0,1]] is not diagonalizable")
P = sp.Matrix([[1, 1], [0, 1]])
Q = sp.Matrix([[1, 0], [1, 1]])
record(P * Q != Q * P, "linalg misconception: AB != BA for the shear pair")
N = sp.Matrix([[0, 1], [0, 0]])
record(N * N == sp.zeros(2, 2) and N != sp.zeros(2, 2), "linalg misconception: nonzero A with A^2 = 0")
record(sp.Matrix([[2, 0], [0, 2]]).det() != 2 * sp.eye(2).det(), "linalg misconception: det(I+I) != det I + det I")
record(sp.Matrix([[1, 0], [0, 0]]).is_diagonalizable() and sp.Matrix([[1, 0], [0, 0]]).det() == 0,
       "linalg misconception: diagonalizable and singular example")

# ---------------------------------------------------------------- physics
record(close(6000 / 3000, 2.0) and close(6000 / 1000, 6.0), "physics: truck 2 m/s^2, car 6 m/s^2 for 6000 N")
I = 12 / (4 + 2)
record(close(I, 2.0) and close(I * 4, 8.0) and close(I * 2, 4.0), "physics: series circuit 2 A, 8 V and 4 V")

# ---------------------------------------------------------------- math
tt = sp.symbols("tt")
yy = sp.Function("yy")
sol1 = sp.dsolve(sp.Eq(yy(tt).diff(tt), 2 * yy(tt)), yy(tt), ics={yy(0): 3}).rhs
record(sp.simplify(sol1 - 3 * sp.exp(2 * tt)) == 0, "math ladder: y'=2y, y(0)=3 -> 3 e^(2t)")
sol2 = 2 * sp.exp(-tt) - sp.exp(-2 * tt)
record(sp.simplify(sol2.diff(tt, 2) + 3 * sol2.diff(tt) + 2 * sol2) == 0 and sol2.subs(tt, 0) == 1
       and sol2.diff(tt).subs(tt, 0) == 0, "math ladder: y''+3y'+2y=0 solution 2e^-t - e^-2t")
record(sum(range(1, 6)) == 5 * 6 // 2 == 15, "math dialogue: sum 1..5 = 15 = 5*6/2")
record(40**2 + 40 + 41 == 41**2, "math misconception: n=40 gives 1681 = 41^2 (not prime)")
p_pos = Fraction(100 * 90, 100 * 90 + 9900 * 5)  # per 10000 people: 90 true positives, 495 false positives
record(p_pos == Fraction(90, 585) == Fraction(2, 13) and abs(float(p_pos) - 0.1538) < 1e-4,
       "math dialogue: P(disease | positive) = 90/585 = 2/13, about 15.4%")

# ---------------------------------------------------------------- chemistry
record(436 + 243 - 2 * 431 == -183, "chem dialogue: delta H = -183 kJ/mol from bond energies")
xs = sp.symbols("xs")
sol = sp.solve(sp.Eq(xs / (1 - xs), 4), xs)
record(sol == [sp.Rational(4, 5)], "chem dialogue: K=4, [A]0=1.0 gives [B]=0.8, [A]=0.2")

# ---------------------------------------------------------------- mechanical
record(close(12 * 2 / 6, 4.0) and close(12 - 12 * 2 / 6, 8.0), "mech dialogue: R_B = 4 kN, R_A = 8 kN")
record(close(8 * 2, 16.0), "mech ladder: max moment 16 kN m at the load")
area = math.pi * 0.020**2 / 4
record(close(area * 1e6, 314.16, 0.01) and close(10e3 / area / 1e6, 31.83, 0.01),
       "mech dialogue: 20 mm rod area 314 mm^2, stress 31.8 MPa")
record(close(250 / 31.83, 7.85, 0.05), "mech dialogue: ratio 250/31.8 about 7.9")
record(close((0.5) ** 2, 0.25) and close(1 / 0.25, 4.0), "mech misconception: halving diameter quadruples stress")

# ---------------------------------------------------------------- electrical
vth = 12 * 3 / (6 + 3)
rth = 6 * 3 / (6 + 3)
record(close(vth, 4.0) and close(rth, 2.0) and close(vth / (rth + 2), 1.0),
       "elec dialogue: Thevenin 4 V, 2 ohm, load current 1 A")
rpar = 3 * 2 / (3 + 2)
itot = 12 / (6 + rpar)
vload = itot * rpar
record(close(rpar, 1.2) and close(itot, 12 / 7.2) and close(vload, 2.0) and close(vload / 2, 1.0),
       "elec dialogue: original circuit check gives load current 1 A")
tau = 10e3 * 100e-6
record(close(tau, 1.0), "elec dialogue: tau = 1 s")
record(close(5 * (1 - math.exp(-1)), 3.16, 0.005) and close(5 * (1 - math.exp(-3)), 4.75, 0.005)
       and close(1 - math.exp(-1), 0.632, 0.001), "elec dialogue: 3.16 V at tau, 4.75 V at 3 tau, 63.2%")
record(close(5 / 10e3 * 1000, 0.5), "elec dialogue: initial current 0.5 mA")
record(close(1 / (1 / 6 + 1 / 3), 2.0), "elec misconception: 6 parallel 3 = 2 ohm")

# ---------------------------------------------------------------- biomedical
record(close(0.8**4, 0.4096, 1e-9), "bio dialogue: (0.8)^4 = 0.4096")
Rg, Tk, Fc = 8.314, 310.0, 96485.0
const = Rg * Tk / Fc * 1000
enernst = Rg * Tk / Fc * math.log(5 / 140) * 1000
record(close(const, 26.7, 0.05) and close(math.log(5 / 140), -3.33, 0.005) and close(enernst, -89.0, 0.1),
       f"bio dialogue: Nernst K+ about {enernst:.1f} mV")

# ---------------------------------------------------------------- programming (gcc, javac, python)
tmp = tempfile.mkdtemp(prefix="lm_verify_")
try:
    if shutil.which("gcc"):
        src = os.path.join(tmp, "a.c")
        with open(src, "w") as fh:
            fh.write('#include <stdio.h>\n'
                     'void f(int a[10]) { printf("inside f: %zu\\n", sizeof(a)); }\n'
                     'int main(void) { int arr[10]; printf("in main: %zu\\n", sizeof(arr)); f(arr); return 0; }\n')
        exe = os.path.join(tmp, "a")
        c = subprocess.run(["gcc", "-std=c11", "-w", "-o", exe, src], capture_output=True, text=True)
        if c.returncode == 0:
            out = subprocess.run([exe], capture_output=True, text=True).stdout.split("\n")
            record(out[0] == "in main: 40" and out[1] == "inside f: 8",
                   "prog dialogue C: sizeof prints 40 and 8 on this platform (platform dependent)", repr(out[:2]))
        else:
            record(False, "prog dialogue C: compile failed", c.stderr[:200])
    else:
        skip("prog dialogue C", "gcc not found")
    if shutil.which("javac") and shutil.which("java"):
        jd = os.path.join(tmp, "j")
        os.makedirs(jd)
        with open(os.path.join(jd, "Main.java"), "w") as fh:
            fh.write('public class Main { public static void main(String[] x){ '
                     'String a=new String("hi"); String b="hi"; '
                     'System.out.println(a==b); System.out.println(a.equals(b)); } }\n')
        c = subprocess.run(["javac", "Main.java"], cwd=jd, capture_output=True, text=True)
        if c.returncode == 0:
            r_ = subprocess.run(["java", "Main"], cwd=jd, capture_output=True, text=True)
            lines = [ln for ln in r_.stdout.split("\n") if ln.strip()]
            record(lines == ["false", "true"], "prog dialogue Java: == false, equals true", repr(lines))
        else:
            record(False, "prog dialogue Java: compile failed", c.stderr[:200])
    else:
        skip("prog dialogue Java", "javac/java not found")
finally:
    shutil.rmtree(tmp, ignore_errors=True)

# Python mutable default and aliasing
def f_default(v, acc=[]):
    acc.append(v)
    return acc


f_default(1)
second = f_default(2)
record(second == [1, 2], "prog misconception: mutable default argument keeps state ([1, 2])")
a_ = [1, 2]
b_ = a_
b_.append(3)
record(a_ == [1, 2, 3] and a_ is b_, "prog misconception: aliasing, a becomes [1, 2, 3]")
record(7 // 2 == 3 and -7 // 2 == -4 and 7 % 3 == 1 and 3 / 2 == 1.5, "prog misconception: Python //, %, / values")

# ---------------------------------------------------------------- report
width = max(len(r_[1]) for r_ in results)
for status, name, detail in results:
    print(f"{status:8s} {name}" + (f"   [{detail}]" if detail and status != "PASS" else ""))
counts = {s: sum(1 for r_ in results if r_[0] == s) for s in ("PASS", "FAIL", "SKIPPED")}
print(f"\nPASS {counts['PASS']}  FAIL {counts['FAIL']}  SKIPPED {counts['SKIPPED']}")
sys.exit(1 if counts["FAIL"] else 0)
