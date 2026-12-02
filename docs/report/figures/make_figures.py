"""Redraw the report's two figures as vector PDFs.

Run from the repository root:
    .venv/bin/python docs/report/figures/make_figures.py

Figure 1 reads the training history in artifacts/runs/baseline-01/results.csv.
Figure 2 uses the values recorded in results/comparison.md.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

OUT = Path(__file__).resolve().parent
HISTORY = Path("artifacts/runs/baseline-01/results.csv")

plt.rcParams.update(
    {
        "font.family": "serif",
        "font.size": 9,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "grid.color": "#dddddd",
        "grid.linewidth": 0.6,
        "pdf.fonttype": 42,
    }
)
BLUE, GREEN, ORANGE = "#2f5d9e", "#4a8a4a", "#c98a2e"


def training_curve() -> None:
    rows = [line.split(",") for line in HISTORY.read_text().splitlines()]
    header = [h.strip() for h in rows[0]]
    data = [[float(v) for v in r] for r in rows[1:]]
    col = {name: [r[header.index(name)] for r in data] for name in header}
    epochs = [int(e) for e in col["epoch"]]
    best = 16

    fig, ax = plt.subplots(figsize=(3.3, 2.1))
    ax.plot(epochs, col["metrics/mAP_0.5"], "o-", ms=2.5, lw=1.2, color=BLUE, label="mAP@50")
    ax.plot(
        epochs, col["metrics/mAP_0.5:0.95"], "s-", ms=2.5, lw=1.2, color=GREEN, label="mAP@50:95"
    )
    ax.axvline(best, color="#888888", ls="--", lw=0.8)
    ax.text(best - 0.3, 0.05, "selected\n(epoch 16)", ha="right", va="bottom", fontsize=7, color="#555555")
    ax.set_xlabel("Epoch index")
    ax.set_ylabel("Validation score")
    ax.set_xlim(-0.5, 19.5)
    ax.set_xticks(range(0, 20, 2))
    ax.set_ylim(0, 0.6)
    ax.legend(frameon=False, loc="center right", fontsize=7.5)
    fig.tight_layout(pad=0.3)
    fig.savefig(OUT / "training_curve.pdf")
    plt.close(fig)


def resolution_comparison() -> None:
    panels = [
        ("Overall\nmAP@50:95", [0.239, 0.262], "{:.3f}", BLUE),
        ("Small-object\nAP@50:95", [0.097, 0.141], "{:.3f}", BLUE),
        ("CPU latency\n(ms)", [26.4, 50.5], "{:.1f}", ORANGE),
    ]
    labels = ["640", "960"]
    fig, axes = plt.subplots(1, 3, figsize=(3.3, 1.9))
    for ax, (title, values, fmt, color) in zip(axes, panels):
        bars = ax.bar(labels, values, width=0.6, color=[color + "99", color])
        ax.set_title(title, fontsize=7.5)
        ax.set_ylim(0, max(values) * 1.25)
        ax.grid(axis="x", visible=False)
        ax.tick_params(axis="y", labelsize=6.5)
        ax.tick_params(axis="x", labelsize=7.5)
        for bar, v in zip(bars, values):
            ax.text(bar.get_x() + bar.get_width() / 2, v, fmt.format(v), ha="center", va="bottom", fontsize=6.5)
    fig.supxlabel("Input resolution (pixels per side)", fontsize=7.5)
    fig.tight_layout(pad=0.3, w_pad=0.6)
    fig.savefig(OUT / "resolution_comparison.pdf")
    plt.close(fig)


if __name__ == "__main__":
    training_curve()
    resolution_comparison()
