import sys
from math import gcd, isqrt

SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59,
         61, 67, 71, 73, 79, 83, 89, 97)
# Deterministic Miller-Rabin bases for n < 2**64.
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
PRIMORIAL = 1
for _p in SMALL:
    PRIMORIAL *= _p


def is_prime(n):
    # Caller guarantees n has no prime factor <= 97 (or n < 100).
    if n < 100:
        return n in SMALL
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    """Brent's Pollard rho; returns a nontrivial factor of composite n."""
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    gcd_local = gcd
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        m = 128
        x = ys = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = m if m < r - k else r - k
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd_local(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd_local(x - ys, n)
        if g != n:
            return g
        c += 1


def sigma(n):
    result = 1
    if gcd(n, PRIMORIAL) > 1:
        for p in SMALL:
            if p * p > n:
                break
            if n % p == 0:
                term = 1
                power = 1
                while n % p == 0:
                    n //= p
                    power *= p
                    term += power
                result *= term
                if n == 1:
                    return result
    if n == 1:
        return result
    # Factor the remaining part (all prime factors > 97) into a list.
    factors = []
    stack = [n]
    while stack:
        v = stack.pop()
        if v == 1:
            continue
        if is_prime(v):
            factors.append(v)
            continue
        r = isqrt(v)
        if r * r == v:
            stack.append(r)
            stack.append(r)
            continue
        d = rho(v)
        stack.append(d)
        stack.append(v // d)
    factors.sort()
    i = 0
    total = len(factors)
    while i < total:
        p = factors[i]
        term = 1
        power = 1
        while i < total and factors[i] == p:
            power *= p
            term += power
            i += 1
        result *= term
    return result


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    nums = list(map(int, data))
    count = nums[0]
    xs = nums[1:1 + count]
    if len(xs) < count:  # tolerate a missing/short count line
        xs = nums[1:] if len(nums) > 1 else nums
    cache = {}
    out = []
    for x in xs:
        v = cache.get(x)
        if v is None:
            v = sigma(x)
            cache[x] = v
        out.append(str(v))
    sys.stdout.write("\n".join(out))
    if out:
        sys.stdout.write("\n")


if __name__ == "__main__":
    main()
