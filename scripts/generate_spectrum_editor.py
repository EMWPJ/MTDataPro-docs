#!/usr/bin/env python3
"""Generate spectrum editor workflow figure."""

from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUTPUT = Path(__file__).resolve().parents[1] / "source" / "_static" / "images" / "spectrum_editor.png"


def box(ax, x, y, w, h, title, subtitle, color):
    p = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.02,rounding_size=0.08",
        linewidth=1.2, edgecolor=color, facecolor="#FAFCFE",
    )
    ax.add_patch(p)
    ax.text(x + w / 2, y + h * 0.62, title, ha="center", va="center", fontsize=10, fontweight="bold")
    ax.text(x + w / 2, y + h * 0.28, subtitle, ha="center", va="center", fontsize=8, color="#444")


def main():
    plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
    plt.rcParams["axes.unicode_minus"] = False

    fig, ax = plt.subplots(figsize=(11, 4), dpi=150)
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 4)
    ax.axis("off")

    ax.text(5.5, 3.65, "Edit Spectrum 操作流程", ha="center", fontsize=13, fontweight="bold")

    steps = [
        ("① FFT 完成", "测点已有 FC 数据", "#2980B9"),
        ("② 打开编辑器", "Edit Spectrum", "#27AE60"),
        ("③ 筛选频点", "Delete Freq / 自动筛选", "#E67E22"),
        ("④ 自动筛选", "MD / GA / Auto Select", "#8E44AD"),
        ("⑤ Save All", "保存全部版本", "#16A085"),
        ("⑥ Export EDI", "Impedance 格式", "#C0392B"),
    ]
    w, h = 1.55, 1.1
    y = 1.5
    xs = [0.35 + i * 1.75 for i in range(len(steps))]
    for i, ((t, s, c), x) in enumerate(zip(steps, xs)):
        box(ax, x, y, w, h, t, s, c)
        if i < len(steps) - 1:
            ax.add_patch(FancyArrowPatch(
                (x + w + 0.03, y + h / 2), (xs[i + 1] - 0.03, y + h / 2),
                arrowstyle="-|>", mutation_scale=11, color="#7F8C8D", linewidth=1.1,
            ))

    ax.text(5.5, 0.55, "入口：测点右键 → Edit Spectrum（须先完成 FFT Process）",
            ha="center", fontsize=9, color="#555")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUTPUT, bbox_inches="tight", facecolor="white")
    print(f"Saved: {OUTPUT}")


if __name__ == "__main__":
    main()
