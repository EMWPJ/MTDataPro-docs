#!/usr/bin/env python3
"""Generate MTDataPro user workflow overview figure for docs-site."""

from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUTPUT = Path(__file__).resolve().parents[1] / "source" / "_static" / "images" / "user_workflow.png"

STEPS = [
    ("1. 创建工程", "Project → New Project"),
    ("2. 导入测点", "测段右键 → Load Sites"),
    ("3. 配置方案", "Project Setting → Process Schema"),
    ("4. FFT 处理", "右键 → FFT Process"),
    ("5. 频谱筛选", "Edit Spectrum"),
    ("6. 导出 EDI", "Export EDI → Impedance"),
]

COLORS = ["#2980B9", "#27AE60", "#8E44AD", "#E67E22", "#C0392B", "#16A085"]


def draw_box(ax, x, y, w, h, title, subtitle, color):
    box = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle="round,pad=0.02,rounding_size=0.08",
        linewidth=1.5,
        edgecolor=color,
        facecolor="#F8FBFF",
    )
    ax.add_patch(box)
    ax.text(x + w / 2, y + h * 0.62, title, ha="center", va="center", fontsize=11, fontweight="bold")
    ax.text(x + w / 2, y + h * 0.28, subtitle, ha="center", va="center", fontsize=8.5, color="#444444")


def main():
    plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
    plt.rcParams["axes.unicode_minus"] = False

    fig, ax = plt.subplots(figsize=(12, 3.2), dpi=150)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 3.2)
    ax.axis("off")

    w, h = 1.75, 1.35
    y = 1.0
    xs = [0.35 + i * 1.95 for i in range(len(STEPS))]

    for i, ((title, subtitle), x, color) in enumerate(zip(STEPS, xs, COLORS)):
        draw_box(ax, x, y, w, h, title, subtitle, color)
        if i < len(STEPS) - 1:
            arrow = FancyArrowPatch(
                (x + w + 0.02, y + h / 2),
                (xs[i + 1] - 0.02, y + h / 2),
                arrowstyle="-|>",
                mutation_scale=12,
                linewidth=1.2,
                color="#7F8C8D",
            )
            ax.add_patch(arrow)

    ax.text(
        6,
        2.65,
        "MTDataPro 典型数据处理流程（用户视角）",
        ha="center",
        va="center",
        fontsize=14,
        fontweight="bold",
        color="#2C3E50",
    )

    legend = [
        mpatches.Patch(color="#F8FBFF", edgecolor="#2980B9", label="按从左到右顺序操作；可在工区/测段层级批量执行 FFT 与导出"),
    ]
    ax.legend(handles=legend, loc="lower center", bbox_to_anchor=(0.5, -0.02), frameon=False, fontsize=8)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUTPUT, bbox_inches="tight", facecolor="white")
    print(f"Saved: {OUTPUT}")


if __name__ == "__main__":
    main()
