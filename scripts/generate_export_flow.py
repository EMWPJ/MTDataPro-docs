#!/usr/bin/env python3
"""Generate EDI export flow diagram."""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUTPUT = Path(__file__).resolve().parents[1] / "source" / "_static" / "images" / "edi_export_flow.png"


def main():
    plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
    plt.rcParams["axes.unicode_minus"] = False

    fig, ax = plt.subplots(figsize=(9, 4.5), dpi=150)
    ax.set_xlim(0, 9)
    ax.set_ylim(0, 4.5)
    ax.axis("off")

    ax.text(4.5, 4.1, "EDI 导出入口（对照软件右键菜单）", ha="center", fontsize=12, fontweight="bold")

    levels = [
        ("测点 Site", "Export EDI\nImpedance / Spectrum / MTpy / PLT", "#2980B9"),
        ("测段 Group", "Export EDIs\n批量导出各格式", "#27AE60"),
        ("工区 WorkArea", "Export EDI", "#E67E22"),
        ("工程 Project", "Export EDI / Export EDI (Flat)", "#8E44AD"),
    ]
    y = 2.2
    for i, (title, sub, color) in enumerate(levels):
        x = 0.4 + i * 2.15
        box = FancyBboxPatch(
            (x, y), 1.95, 1.35,
            boxstyle="round,pad=0.02,rounding_size=0.08",
            linewidth=1.2, edgecolor=color, facecolor="#FAFCFE",
        )
        ax.add_patch(box)
        ax.text(x + 0.975, y + 0.88, title, ha="center", fontsize=9.5, fontweight="bold")
        ax.text(x + 0.975, y + 0.42, sub, ha="center", fontsize=7.5, color="#444")

    ax.add_patch(FancyArrowPatch((4.5, 1.55), (4.5, 2.05), arrowstyle="-|>", color="#7F8C8D", lw=1.2))
    ax.text(4.5, 1.25, "前提：FFT Process 完成 + Edit Spectrum 筛选保存", ha="center", fontsize=9, color="#555")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUTPUT, bbox_inches="tight", facecolor="white")
    print(f"Saved: {OUTPUT}")


if __name__ == "__main__":
    main()
