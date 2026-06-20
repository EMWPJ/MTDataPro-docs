#!/usr/bin/env python3
"""Generate instrument format recognition diagram for docs-site."""

from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

OUTPUT = Path(__file__).resolve().parents[1] / "source" / "_static" / "images" / "instrument_formats.png"

INSTRUMENTS = [
    ("Phoenix MTU-5/5A", ".tbl", "#2980B9"),
    ("Phoenix MTU-5C/8A", "recmeta.json", "#3498DB"),
    ("Metronix", ".mxsite", "#27AE60"),
    ("LEMI", ".lemi", "#8E44AD"),
    ("RMT", ".tr1/.tr2/.tr3", "#E67E22"),
    ("CASRMT", ".rmtjson", "#D35400"),
    ("ATTS", ".atts", "#16A085"),
    ("AGEXXL", ".dat", "#7F8C8D"),
    ("EDI (已处理)", ".edi", "#C0392B"),
]


def main():
    plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
    plt.rcParams["axes.unicode_minus"] = False

    fig, ax = plt.subplots(figsize=(10, 5.5), dpi=150)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis("off")

    ax.text(5, 5.5, "Load Sites 自动识别：文件扩展名 → 仪器类型", ha="center", fontsize=13, fontweight="bold")

    for i, (name, ext, color) in enumerate(INSTRUMENTS):
        row, col = divmod(i, 3)
        x = 0.5 + col * 3.2
        y = 3.8 - row * 1.6
        rect = mpatches.FancyBboxPatch(
            (x, y), 2.9, 1.2,
            boxstyle="round,pad=0.02,rounding_size=0.06",
            linewidth=1.2, edgecolor=color, facecolor="#FAFCFE",
        )
        ax.add_patch(rect)
        ax.text(x + 1.45, y + 0.75, name, ha="center", fontsize=9.5, fontweight="bold")
        ax.text(x + 1.45, y + 0.35, ext, ha="center", fontsize=9, color="#555555", family="monospace")

    ax.annotate(
        "", xy=(5, 0.9), xytext=(5, 1.5),
        arrowprops=dict(arrowstyle="-|>", color="#7F8C8D", lw=1.5),
    )
    ax.text(5, 0.55, "统一入口：测段右键 → Load Sites", ha="center", fontsize=10, color="#2C3E50")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUTPUT, bbox_inches="tight", facecolor="white")
    print(f"Saved: {OUTPUT}")


if __name__ == "__main__":
    main()
