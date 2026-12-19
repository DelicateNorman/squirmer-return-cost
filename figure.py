import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import brentq

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "font.size": 10,
        "axes.labelcolor": "#122d43",
        "text.color": "#122d43",
        "xtick.color": "#122d43",
        "ytick.color": "#122d43",
    }
)
fig, (ax, bx) = plt.subplots(
    1, 2, figsize=(10.6, 3.9), gridspec_kw={"width_ratios": [1.2, 1]}
)


def F(y, t):
    u = 2 * np.pi * (t + 3 * y)
    return 4 * y + np.arctan2(0.985 * np.sin(u), 1 - 0.985 * np.cos(u)) / np.pi


t = np.linspace(0, 1, 721)
for j in range(-2, 3):
    ax.plot(t, (j - t) / 3, lw=4, color="#efc079", alpha=0.62)
for i, c in enumerate(np.linspace(-0.9, 0.9, 13)):
    y = [brentq(lambda p: F(p, s) - c, -2, 2) for s in t]
    ax.plot(t, y, lw=2 if i == 6 else 1.1, color="#0a4259" if i == 6 else "#078075")
ax.set(
    xlim=(0, 1),
    ylim=(-0.365, 0.365),
    xlabel="Cycle time",
    ylabel=r"Meridian coordinate $y$",
)
ax.set_title("Material tracks and return bands", loc="left", weight="bold", pad=12)
u = np.linspace(0, 1, 501)
a = (1 + (8 * np.pi) ** 2) / np.cosh(4 * np.pi**2)
bx.plot(u, -24 * a * 1e13 * np.cos(2 * np.pi * u), lw=2.4, color="#a54926")
bx.axhline(0, ls="--", color="#597488", lw=1)
bx.set(
    xlim=(0, 1),
    ylim=(-2.65, 2.65),
    xlabel=r"Position within one pitch, $y/d$",
    ylabel=r"$(p_{\rm trial}-3)\,10^{13}$, first harmonic",
)
bx.set_title("A small change of inverse speed", loc="left", weight="bold", pad=12)
for a in [ax, bx]:
    a.grid(alpha=0.16)
    a.set_xticks([0, 0.25, 0.5, 0.75, 1])
fig.subplots_adjust(left=0.085, right=0.96, bottom=0.19, top=0.86, wspace=0.36)
fig.savefig("stroke.png", dpi=195)
