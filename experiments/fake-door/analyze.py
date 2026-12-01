"""Read the fake-door test: python3 analyze.py A_visitors A_signups B_visitors B_signups"""
import sys, random, math

def wilson(k, n, z=1.96):
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)

def p_a_better(ka, na, kb, nb, draws=100_000, seed=1):
    rnd = random.Random(seed)
    wins = sum(rnd.betavariate(1 + ka, 1 + na - ka) > rnd.betavariate(1 + kb, 1 + nb - kb) for _ in range(draws))
    return wins / draws

if __name__ == "__main__":
    na, ka, nb, kb = map(int, sys.argv[1:5])
    for name, k, n in (("A €15", ka, na), ("B €25", kb, nb)):
        lo, hi = wilson(k, n)
        rate = k / n if n else 0
        print(f"{name}: {k}/{n} = {rate:.1%}  (95% CI {lo:.1%}–{hi:.1%})")
    print(f"P(€15 converts better than €25) = {p_a_better(ka, na, kb, nb):.0%}")
    ok = na >= 100 and ka / max(na, 1) >= 0.05
    print("Decision:", "€15 passes the 5% goal" if ok else ("not enough traffic yet" if na < 100 else "€15 below the 5% goal"))
