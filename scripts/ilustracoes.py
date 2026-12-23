"""Gera as ilustrações SVG do site de Meta-heurísticas."""
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)

NAVY = "#0b2545"
TEAL = "#1b998b"
TEAL_L = "#7fd1c7"
AMBER = "#f2a541"
CORAL = "#e4572e"
INK = "#1d2b3a"
GRID = "#d5dde8"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "mathtext.fontset": "cm",
    "svg.fonttype": "path",
    "axes.edgecolor": INK,
    "axes.labelcolor": INK,
    "xtick.color": INK,
    "ytick.color": INK,
})

rng = np.random.default_rng(7)


def rastrigin(x, y):
    return 20 + x**2 - 10 * np.cos(2 * np.pi * x) + y**2 - 10 * np.cos(2 * np.pi * y)


# ---------------------------------------------------------------- banner
def banner():
    fig = plt.figure(figsize=(16, 5.2), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1])
    fig.patch.set_facecolor(NAVY)
    ax.set_facecolor(NAVY)
    x = np.linspace(-5.2, 5.2, 700)
    y = np.linspace(-1.7, 1.7, 260)
    X, Y = np.meshgrid(x, y)
    Z = rastrigin(X * 0.9, Y * 1.3)
    ax.contour(X, Y, Z, levels=22, colors=TEAL_L, linewidths=0.6, alpha=0.28)
    ax.contourf(X, Y, Z, levels=22, cmap="GnBu_r", alpha=0.10)

    # partículas de um enxame convergindo ao mínimo global (0, 0)
    target = np.array([0.0, 0.0])
    for _ in range(26):
        p = np.array([rng.uniform(-5, 5), rng.uniform(-1.6, 1.6)])
        v = rng.normal(0, 0.25, 2)
        path = [p.copy()]
        for _ in range(9):
            v = 0.65 * v + 0.22 * (target - p) + rng.normal(0, 0.12, 2)
            p = p + v
            path.append(p.copy())
        path = np.array(path)
        ax.plot(path[:, 0], path[:, 1], color=AMBER, lw=0.9, alpha=0.35)
        ax.scatter(path[0, 0], path[0, 1], s=14, color=AMBER, alpha=0.55, lw=0)
        ax.scatter(path[-1, 0], path[-1, 1], s=20, color=AMBER, alpha=0.95, lw=0)
    ax.scatter([0], [0], s=180, marker="*", color="white", zorder=5, lw=0)
    ax.set_xlim(-5.2, 5.2)
    ax.set_ylim(-1.7, 1.7)
    ax.axis("off")
    fig.savefig(OUT / "banner.jpg", facecolor=NAVY, dpi=150, pil_kwargs={"quality": 84})
    plt.close(fig)


# ---------------------------------------------------- bolas d1, d2, d_inf
def bolas():
    fig, ax = plt.subplots(figsize=(5, 5))
    t = np.linspace(0, 2 * np.pi, 400)
    ax.fill([-1, 1, 1, -1], [-1, -1, 1, 1], color=AMBER, alpha=0.18, lw=0)
    ax.plot([-1, 1, 1, -1, -1], [-1, -1, 1, 1, -1], color=AMBER, lw=2.2, ls="--",
            label=r"$d_\infty(x,0) < 1$")
    ax.fill(np.cos(t), np.sin(t), color=TEAL, alpha=0.20, lw=0)
    ax.plot(np.cos(t), np.sin(t), color=TEAL, lw=2.2, ls="--", label=r"$d_2(x,0) < 1$")
    ax.fill([1, 0, -1, 0], [0, 1, 0, -1], color=CORAL, alpha=0.22, lw=0)
    ax.plot([1, 0, -1, 0, 1], [0, 1, 0, -1, 0], color=CORAL, lw=2.2, ls="--",
            label=r"$d_1(x,0) < 1$")
    ax.axhline(0, color=GRID, lw=1, zorder=0)
    ax.axvline(0, color=GRID, lw=1, zorder=0)
    ax.set_aspect("equal")
    ax.set_xlim(-1.35, 1.35)
    ax.set_ylim(-1.35, 1.35)
    ax.set_xticks([-1, 0, 1])
    ax.set_yticks([-1, 0, 1])
    for s in ax.spines.values():
        s.set_visible(False)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.06), ncol=3, frameon=False,
              fontsize=12, handlelength=1.4)
    ax.set_title(r"Bolas abertas $B_1(0)$ em $\mathbb{R}^2$", color=INK, fontsize=14, pad=10)
    fig.tight_layout()
    fig.savefig(OUT / "bolas-metricas.svg", transparent=True)
    plt.close(fig)


# ------------------------------------------ conjunto viável do despacho
def viavel():
    fig, ax = plt.subplots(figsize=(5, 5))
    g = np.linspace(-0.2, 3.4, 300)
    P1, P2 = np.meshgrid(g, g)
    cs = ax.contour(P1, P2, P1**2 + P2**2, levels=[1, 2.25, 4.5, 8, 12.5, 18],
                    colors=GRID, linewidths=1)
    ax.clabel(cs, fontsize=8, fmt="%g", colors="#8896a8")
    ax.fill([0, 3, 3, 0], [0, 0, 3, 3], color=TEAL, alpha=0.07, lw=0)
    ax.plot([0, 3, 3, 0, 0], [0, 0, 3, 3, 0], color=TEAL, lw=1, alpha=0.5)
    ax.plot([0, 3], [3, 0], color=TEAL, lw=3, solid_capstyle="round",
            label=r"$\Omega$ contínuo")
    d = np.arange(0, 3.01, 0.5)
    ax.scatter(d, 3 - d, s=60, color=AMBER, edgecolor=NAVY, lw=1, zorder=4,
               label=r"$\Omega$ discreto (passo 0,5 MW)")
    ax.scatter([1.5], [1.5], s=260, marker="*", color=CORAL, edgecolor=NAVY, lw=0.8,
               zorder=5, label=r"ótimo $(1{,}5;\ 1{,}5)$")
    ax.set_xlabel(r"$P_1$ (MW)", fontsize=12)
    ax.set_ylabel(r"$P_2$ (MW)", fontsize=12)
    ax.set_aspect("equal")
    ax.set_xlim(-0.2, 3.4)
    ax.set_ylim(-0.2, 3.4)
    ax.set_xticks(range(4))
    ax.set_yticks(range(4))
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=2, frameon=False, fontsize=9.5)
    ax.set_title(r"min $P_1^2+P_2^2$  s.a.  $P_1+P_2=3$", color=INK, fontsize=13, pad=10)
    fig.tight_layout()
    fig.savefig(OUT / "conjunto-viavel.svg", transparent=True)
    plt.close(fig)


# --------------------------------------------- paisagem para os cards
def paisagem():
    fig = plt.figure(figsize=(6, 3.2))
    ax = fig.add_axes([0, 0, 1, 1])
    x = np.linspace(-3.2, 3.2, 400)
    y = np.linspace(-1.7, 1.7, 220)
    X, Y = np.meshgrid(x, y)
    Z = rastrigin(X, Y)
    ax.contourf(X, Y, Z, levels=30, cmap="GnBu_r")
    ax.contour(X, Y, Z, levels=30, colors="white", linewidths=0.4, alpha=0.5)
    ax.scatter([0], [0], s=160, marker="*", color=AMBER, edgecolor=NAVY, lw=0.8)
    ax.axis("off")
    fig.savefig(OUT / "paisagem.jpg", dpi=150, pil_kwargs={"quality": 84})
    plt.close(fig)


def recozimento():
    """Trajetória de um simulated annealing sobre uma função 1D multimodal."""
    fig = plt.figure(figsize=(6, 3.2))
    ax = fig.add_axes([0.02, 0.06, 0.96, 0.9])
    x = np.linspace(-4, 4, 800)
    f = lambda t: 0.25 * t**2 + np.sin(3 * t) + 0.6 * np.cos(5 * t)
    ax.fill_between(x, f(x), f(x).max() + 1, color=TEAL, alpha=0.08)
    ax.plot(x, f(x), color=NAVY, lw=2)
    xs = [3.4]
    T = 2.0
    for _ in range(60):
        c = xs[-1] + rng.normal(0, 0.6)
        if abs(c) < 4 and (f(c) < f(xs[-1]) or rng.random() < np.exp(-(f(c) - f(xs[-1])) / T)):
            xs.append(c)
        T *= 0.93
    xs = np.array(xs)
    cols = plt.cm.autumn_r(np.linspace(0.2, 1, len(xs)))
    ax.scatter(xs, f(xs), c=cols, s=28, zorder=4, edgecolor=NAVY, lw=0.5)
    xm = x[np.argmin(f(x))]
    ax.scatter([xm], [f(xm)], s=200, marker="*", color=CORAL, edgecolor=NAVY, zorder=5)
    ax.set_xlim(-4, 4)
    ax.axis("off")
    fig.savefig(OUT / "recozimento.svg", transparent=True)
    plt.close(fig)


banner()
bolas()
viavel()
paisagem()
recozimento()
print(sorted(p.name for p in OUT.iterdir()))
