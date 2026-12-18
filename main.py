import os
from math import gcd

# Deterministic Miller-Rabin bases for n < 2^64; Pollard-Brent below.
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def is_prime(n):
    for p in SMALL:
        if n % p == 0:
            return n == p
    d = n - 1
    r = (d & -d).bit_length() - 1
    d >>= r
    for a in BASES:
        if a % n == 0:
            continue
        x = pow(a % n, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        while g == 1:
            x = y
            q = 1
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g
        c += 1


def sigma(n, cache):
    if n in cache:
        return cache[n]
    orig = n
    fac = {}
    for p in SMALL:
        while n % p == 0:
            fac[p] = fac.get(p, 0) + 1
            n //= p
    stack = [n] if n > 1 else []
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime(m):
            fac[m] = fac.get(m, 0) + 1
        else:
            d = rho(m)
            stack.append(d)
            stack.append(m // d)
    s = 1
    for p, e in fac.items():
        s *= (pow(p, e + 1) - 1) // (p - 1)
    cache[orig] = s
    return s


def main():
    try:
        name = os.listdir("/input")[0]
        src = "/input/" + name
        dst = "/output/" + name.rsplit(".", 1)[0] + ".out"
    except OSError:
        here = os.path.dirname(os.path.abspath(__file__))
        name = os.listdir(here + "/input")[0]
        src = here + "/input/" + name
        os.makedirs(here + "/output", exist_ok=True)
        dst = here + "/output/" + name.rsplit(".", 1)[0] + ".out"
    with open(src, "rb") as f:
        a = list(map(int, f.read().split()))
    cache = {}
    out = [str(sigma(x, cache)) for x in a[1:1 + a[0]]]
    with open(dst, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")


main()
