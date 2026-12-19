"""Independent floating checks: real-space periodization, modal controls and stroke closure."""

import numpy as np
import mpmath as mp
from scipy.integrate import quad
from scipy.special import eval_jacobi
from numpy.polynomial.legendre import leggauss


def cost(m):
    mp.mp.dps = 78
    d = mp.mpf(1) / 4
    # Real-space summation, with midpoint quadrature, no Fourier inputs.
    values = []
    for i in range(m):
        x = (i + mp.mpf("0.5")) * d / m
        values.append(mp.fsum(mp.sech(x + j * d) ** 3 for j in range(-240, 241)))

    def mean(v):
        return mp.fsum(v) / m

    def root(lam):
        return mean((1 - lam / w) ** (-mp.mpf(".5")) for w in values) - 3

    lam = mp.findroot(root, (mp.mpf("5.5"), mp.mpf("5.6")))
    p = [1 / mp.sqrt(1 - lam / w) for w in values]
    assert abs(mean(p) - 3) < mp.mpf("1e-65")
    assert max(abs(w * (1 - 1 / u**2) - lam) for w, u in zip(values, p)) < mp.mpf(
        "1e-65"
    )
    C = 3 * mp.pi / 4 * d * mean(w * (2 + u + 1 / u) for w, u in zip(values, p))
    delta = 2 * mp.pi**2 - C
    print("real-space grid", m, "lambda", mp.nstr(lam, 40), "gain", mp.nstr(delta, 26))
    assert abs(delta / mp.mpf("3.237690572764269e-27") - 1) < mp.mpf("1e-14")
    return delta


def control(m):
    # Direct material integration in x=cos(theta). Use alpha_l=-1/2 int P_l' X_t X_a da.
    a, w = leggauss(2 * m + 8)
    t = 2 * np.pi * np.arange(4 * m + 8)[:, None] / (4 * m + 8)
    b = np.sqrt(5 / (400 * np.pi))
    c = b * np.cos(t)
    s = b * np.sin(t)
    x = a + (1 - a * a) * (c + a * s)
    jac = 1 - 2 * a * c + (1 - 3 * a * a) * s
    rate = 200 * np.pi * (1 - a * a) * (-s + a * c)
    ns = np.arange(1, m + 1)
    coeff = np.array(
        [-0.25 * (mode + 1) * (eval_jacobi(mode - 1, 1, 1, x) * jac * rate) @ w for mode in ns]
    )
    power = (2 * ns + 1) ** 2 / (3 * ns * (ns + 1))
    power[0] = 1
    D = power @ np.mean(coeff**2, axis=1)
    U = np.mean(coeff[0])
    assert abs(U - 2 / 3) < 2e-12
    assert np.max(np.ptp(np.arctanh(x), axis=0)) < 0.25
    assert np.max(jac.max(axis=0) / jac.min(axis=0)) < 1.5
    print(
        "Legendre modes",
        m,
        "stride, D truncation, efficiency estimate",
        U,
        D,
        U**2 / (2 * D),
    )


def excursion():
    # Directly sample the unboxed expression on a denser grid.
    a = np.linspace(0, 0.25, 4001)
    lo = 4 * a * a * (1 - a * a / 16) ** 2

    def integrand(theta):
        z = np.sin(theta)
        T = 3 * z * 16 / 9 * a**3 * np.exp(-1.5 * a)
        b = np.maximum(lo, np.sqrt(T))
        tot = b + np.divide(T, b, out=np.zeros_like(b), where=b > 0)
        score = (1 - 1.5 * z * a - 3 * a**2 / 8 + tot) / (1 + 2.5 * a * a)
        return np.cos(theta) ** 2 * score.min()

    val = quad(integrand, 0, np.pi / 2, epsabs=1e-7)[0]
    K = quad(lambda v: 1 / (1 + 2.5 * v * v), 0, 0.25)[0]
    print("unboxed lower estimate", 3 * np.pi * val / (2 * K))
    assert 15.25 < 3 * np.pi * val / (2 * K) < 15.5


def cycle():
    # Uncut inverse labels with a smooth monotone phase staircase.
    # Use this only to check kinematics on an interior band, not pole regularity.
    from scipy.optimize import brentq

    for h in (0.8, 0.98):

        def F(y, t):
            phase = t + 3 * y
            return 4 * y + h * np.sin(2 * np.pi * phase) / (2 * np.pi)

        def v(y, t):
            g = 1 + h * np.cos(2 * np.pi * (t + 3 * y))
            return (1 - g) / (1 + 3 * g)

        A = np.linspace(-2, 2, 19)
        t = np.linspace(0, 1, 161)
        Y = np.array([[brentq(lambda y: F(y, s) - a, -2, 2) for s in t] for a in A])
        v0 = v(Y, t)
        dt = 1e-5
        err = np.max(abs(F(Y + dt * v0, t + dt) - F(Y - dt * v0, t - dt)) / (2 * dt))
        print(
            "inverse label",
            h,
            "max span, closure and transport errors",
            np.ptp(Y, axis=1).max(),
            np.max(abs(Y[:, -1] - Y[:, 0])),
            err,
        )
        assert np.max(abs(Y[:, -1] - Y[:, 0])) < 2e-12 and err < 2e-7
        assert np.max(np.ptp(Y, axis=1)) < 0.25


if __name__ == "__main__":
    a = cost(10)
    b = cost(24)
    assert abs(a - b) < mp.mpf("1e-60")
    for m in (8, 16, 32):
        control(m)
    excursion()
    cycle()
