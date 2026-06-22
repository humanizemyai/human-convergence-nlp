#!/usr/bin/env python3
"""Figures for the AI-register diffusion study. Reads data/processed/convergence.json."""
import json
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(__file__)
DATA = os.path.join(HERE, "..", "data", "processed", "convergence.json")
FIG = os.path.join(HERE, "..", "figures")
os.makedirs(FIG, exist_ok=True)
d = json.load(open(DATA, encoding="utf-8"))
FIELDS = d["fields"]
YEARS = d["years"]
# JSON serialized int year-keys as strings — normalize back to int.
R = {f: {int(y): v for y, v in d["by_field_year"][f].items()} for f in FIELDS}

COLORS = {"cs.CL": "#EC4899", "math.PR": "#9aa0aa", "q-bio.NC": "#3b6fd6"}
NICE = {"cs.CL": "cs.CL (computational linguistics)", "math.PR": "math.PR (probability — control)",
        "q-bio.NC": "q-bio.NC (neuroscience — control)"}
INK = "#1a1a2e"
plt.rcParams.update({"font.size": 11, "axes.edgecolor": "#cccccc", "axes.grid": True,
                     "grid.color": "#eeeeee", "figure.dpi": 130})
CHATGPT_X = 2022.9  # ChatGPT public release, late Nov 2022

# ---- Figure 1: diffusion curves with CI + ChatGPT line ----
fig, ax = plt.subplots(figsize=(8.8, 4.8))
for f in FIELDS:
    xs = [y for y in YEARS if y in R[f]]
    ys = [R[f][y]["pure_stylistic_per_10k_words"] for y in xs]
    lo = [R[f][y]["pure_ci_lo"] for y in xs]
    hi = [R[f][y]["pure_ci_hi"] for y in xs]
    ax.fill_between(xs, lo, hi, color=COLORS[f], alpha=0.12)
    ax.plot(xs, ys, "-o", color=COLORS[f], lw=2, ms=5, label=NICE[f])
ax.axvline(CHATGPT_X, color="#222", lw=1.3, ls="--")
ax.annotate("ChatGPT\n(Nov 2022)", (CHATGPT_X, ax.get_ylim()[1] * 0.92), fontsize=8.5,
            ha="center", color="#222")
ax.set_xlabel("Year of submission   (2026 = partial, Jan–Jun)")
ax.set_ylabel("AI-register words per 10k words")
ax.set_title("AI-register vocabulary diffuses into human abstracts after ChatGPT\n"
             "(pure-stylistic words — no topical reason to rise in math or neuroscience)",
             fontsize=11, color=INK)
ax.legend(frameon=False, fontsize=9.5)
fig.tight_layout(); fig.savefig(os.path.join(FIG, "fig1_diffusion.png")); plt.close(fig)

# ---- Figure 2: fold-change bars ----
fc = d["fold_change_pure_stylistic"]
fig, ax = plt.subplots(figsize=(7, 4.3))
fs = [f for f in FIELDS if f in fc]
vals = [fc[f]["fold_change"] for f in fs]
ax.bar(range(len(fs)), vals, color=[COLORS[f] for f in fs], edgecolor="white", width=0.6)
for i, (f, v) in enumerate(zip(fs, vals)):
    ax.annotate(f"{v:.1f}×", (i, v + 0.08), ha="center", fontsize=12, color=INK)
    ax.annotate(f"{fc[f]['pre_2019_21']:.1f} → {fc[f]['post_2024_26']:.1f}", (i, 0.15),
                ha="center", fontsize=8.5, color="white")
ax.axhline(1.0, color="#888", lw=1, ls="--")
ax.set_xticks(range(len(fs))); ax.set_xticklabels([NICE[f].split(" (")[0] for f in fs])
ax.set_ylabel("Fold-change (2024–26 vs 2019–21)")
ax.set_title("Diffusion strongest where LLM adoption is highest; weakest in the math control",
             fontsize=10.6, color=INK)
fig.tight_layout(); fig.savefig(os.path.join(FIG, "fig2_fold_change.png")); plt.close(fig)

# ---- Figure 3: iconic single markers in cs.CL (spike + pullback) ----
fig, ax = plt.subplots(figsize=(8.8, 4.4))
for mk, col in [("delve", "#EC4899"), ("intricate", "#A855F7"), ("underscore", "#3b6fd6"),
                ("showcase", "#1B9E4B")]:
    ys = [R["cs.CL"][y]["incidence_pct"][mk] for y in YEARS if y in R["cs.CL"]]
    xs = [y for y in YEARS if y in R["cs.CL"]]
    ax.plot(xs, ys, "-o", color=col, lw=2, ms=4, label=mk)
ax.axvline(CHATGPT_X, color="#222", lw=1.3, ls="--")
ax.set_xlabel("Year   (cs.CL abstracts; 2026 partial)")
ax.set_ylabel("% of abstracts using the word")
ax.set_title("Iconic AI-register words in cs.CL: surge in 2023–24, partial pullback in 2025–26",
             fontsize=10.8, color=INK)
ax.legend(frameon=False, ncol=4, fontsize=9.5)
fig.tight_layout(); fig.savefig(os.path.join(FIG, "fig3_markers.png")); plt.close(fig)

print("Saved figures:")
for f in sorted(os.listdir(FIG)):
    print("  ", f)
