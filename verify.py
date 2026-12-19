"""Rigorous scalar bounds via Arb. No extremizer of the full problem is assumed."""

from flint import arb, ctx

ctx.prec = 232
pi = arb.pi()
d = arb(1) / 4
k = arb(5) / 2


def lower(n):
    # m bins in tanh |q|, n bins in actual peak-to-peak distance.
    # The box lower bound decreases with r at fixed D and E:
    # instead bound the negative term with r_hi, the positive term with r_lo.
    m = 2 * n
    norm = (d * k.sqrt()).atan() / k.sqrt()

    def primitive(z):
        return (z * (1 - z * z).sqrt() + z.asin()) / 2

    data = []
    for j in range(n):
        a, b = j * d / n, (j + 1) * d / n
        lo = 4 * a * a * (1 - d * d / 16) ** 2
        term = arb(16) / 9 * a**3 * (-3 * d / 2).exp()
        data.append((b, lo, term))
    total = arb(0)
    for i in range(m):
        z0 = arb(i) / m
        z1 = arb(i + 1) / m
        best = arb(10)
        for b, lo, term in data:
            T = 3 * z0 * term
            # Minimum of E+T/E under E>=lo; the zero endpoint is by continuity.
            if lo == 0:
                val = arb(0)
            elif lo > T.sqrt():
                val = lo + T / lo
            else:
                val = 2 * T.sqrt()
            bound = (1 - 3 * z1 * b / 2 - 3 * b * b / 8 + val) / (1 + k * b * b)
            best = best.min(bound)
        assert best > 0
        total += 2 * best * (primitive(z1) - primitive(z0))
    return 3 * pi / 4 * total / norm


def waves():
    omega = 8 * pi
    a = (1 + omega**2) / (pi * omega / 2).cosh()
    # a_(j+1)/a_j <= 8 exp(-4 pi^2) for j>=1.
    ratio = 8 * (-4 * pi**2).exp()
    Z = 2 * a / (1 - ratio)
    assert Z < arb("2e-14")
    var = arb(2) * a**2 * arb(1, ratio**2 / (1 - ratio**2))
    z = arb(0, Z)
    trial = (arb(16) / 3 - 48 * z) / (1 - 4 * z)
    dual = (arb(64) / 9) / (
        arb(2) / 3 + 10 * z / 3 + 2 * ((1 + z) * (arb(1) / 9 + z)).sqrt()
    )
    # Cover the optimum by the explicit feasible improvement and the dual ceiling.
    J = 3 * pi**2 / 8 * var * trial.union(dual)
    assert J > arb("3.23769057276e-27") and J < arb("3.23769057277e-27")
    print("first Fourier ratio", a.str(20))
    print("constant-speed cost", (2 * pi**2).str(45))
    print("improvement", J.str(20))
    print("wave optimum C", (2 * pi**2 - J).str(47))
    return J


def test_control(n, b, c, orientation=1):
    radius = (b * b + c * c).sqrt()
    loss = 2 * radius + radius**2
    speed = orientation * 8 * pi * n * b * c / 15
    assert 2 * radius < 1
    assert (1 + 2 * radius) / (1 - 2 * radius) < arb(3) / 2
    assert 2 * radius / (1 - loss) < d
    assert (speed - arb(2) / 3).contains(0) and speed.rad() < arb("1e-45")
    return 2 * radius / (1 - loss), (1 + 2 * radius) / (1 - 2 * radius)


def main():
    print("grid | certified lower expression")
    for n in (32, 128, 256):
        val = lower(n)
        print(n, val.str(14))
    assert val > arb("15.22")
    waves()
    b = (arb(5) / (400 * pi)).sqrt()
    print("smooth control: excursion bound and area ratio bound")
    print(*[v.str(12) for v in test_control(100, b, b)])
    bad = [
        (100, b, b, -1),
        (99, b, b),
        (100, 2 * b, b / 2),
        (25, 2 * b, 2 * b),
        (100, b, arb(0, 1)),
        (100, b, 0 * b),
    ]
    for row in bad:
        try:
            test_control(*row)
        except AssertionError:
            continue
        raise RuntimeError("mutation not detected")
    print(
        len(bad),
        "mutations rejected, including same-stride controls failing the sufficient checks",
    )


if __name__ == "__main__":
    main()
