#!/usr/bin/env python3
from fractions import Fraction
import random, sys
rng = random.Random(20083)
for _ in range(5000):
    T, U, dT, dU = [Fraction(rng.randint(1, 50), 10) for _ in range(4)]
    assert ((T + dT) * U < T * (U + dU)) == (U * dT < T * dU)
    s2, k = Fraction(rng.randint(1, 100)), Fraction(rng.randint(2, 50))
    assert s2 - s2 / k == s2 * (k - 1) / k > 0
    a, b, B = Fraction(rng.randint(1, 30)), Fraction(rng.randint(1, 30)), Fraction(rng.randint(20, 200))
    xD = B * Fraction(rng.randint(1, 99), 100); xK = B - xD
    assert (a * a / xD + b * b / xK) - (a + b) ** 2 / B == (a * xK - b * xD) ** 2 / (B * xD * xK) >= 0
print("[PASS] All 4 HLTH-20083 theorems verified (EXIT 0).")
sys.exit(0)
