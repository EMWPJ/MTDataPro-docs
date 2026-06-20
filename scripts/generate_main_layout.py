#!/usr/bin/env python3
"""Generate MTDataPro main window layout figure for docs-site."""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

OUTPUT = Path(__file__).resolve().parents[1] / "source" / "_static" / "images" / "main_layout.png"


def panel(ax, x, y, w, h, title, fill, items=None):
    box = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle="round,pad=0.01,rounding_size=0.05",
        linewidth=1.4,
        edgecolor="#2C3E50",
        facecolor=fill,
    )
    ax.add_patch(box)
    ax.text(x + w / 2, y + h - 0.18, title, ha="center", va="top", fontsize=11, fontweight="bold")
    if items:
        for i, item in enumerate(items):
            ax.text(x + 0.12, y + h - 0.45 - i * 0.28, f"• {item}", ha="left", va="top", fontsize=8.5)


def main():
    plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
    plt.rcParams["axes.unicode_minus"] = False

    fig, ax = plt.subplots(figsize=(10, 5.5), dpi=150)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.5)
    ax.axis("off")

    # Window frame
    frame = Rectangle((0.2, 0.3), 9.6, 4.9, linewidth=2, edgecolor="#34495E", facecolor="#FAFAFA")
    ax.add_patch(frame)
    ax.text(5, 5.05, "MTDP 主界面", ha="center", va="center", fontsize=13, fontweight="bold")

    # Menu bar
    menu = FancyBboxPatch(
        (0.35, 4.75),
        9.3,
        0.35,
        boxstyle="round,pad=0.005,rounding_size=0.02",
        linewidth=1,
        edgecolor="#7F8C8D",
        facecolor="#ECF0F1",
    )
    ax.add_patch(menu)
    ax.text(0.55, 4.92, "Project | Project Setting | Tools | ...", ha="left", va="center", fontsize=8.5)

    # Left project tree
    panel(
        ax,
        0.45,
        0.55,
        2.4,
        4.0,
        "Project 工程树",
        "#E8F4FD",
        ["工程", "  └ 工区", "      └ 测段", "          └ 测点"],
    )

    # Right ViewTab
    panel(ax, 3.1, 2.35, 6.4, 2.2, "ViewTab", "#FFF8E8")
    tabs = ["Map", "Time Series", "Curve", "Threads", "Calibration"]
    tab_w = 6.0 / len(tabs)
    for i, tab in enumerate(tabs):
        tx = 3.35 + i * tab_w
        color = "#F39C12" if tab == "Curve" else "#FFFFFF"
        tab_box = FancyBboxPatch(
            (tx, 4.05),
            tab_w - 0.05,
            0.35,
            boxstyle="round,pad=0.005,rounding_size=0.02",
            linewidth=1,
            edgecolor="#B7950B",
            facecolor=color,
        )
        ax.add_patch(tab_box)
        ax.text(tx + (tab_w - 0.05) / 2, 4.22, tab, ha="center", va="center", fontsize=7.5)

    ax.text(6.3, 3.2, "勾选测点后在此区域\n显示地图 / 曲线 / 时序等", ha="center", va="center", fontsize=10, color="#555")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUTPUT, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    main()
