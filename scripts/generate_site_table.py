#!/usr/bin/env python3
"""Generate site table edit workflow figure."""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUTPUT = Path(__file__).resolve().parents[1] / "source" / "_static" / "images" / "site_table_edit.png"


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

    fig, ax = plt.subplots(figsize=(10, 3.8), dpi=150)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 3.8)
    ax.axis("off")

    ax.text(5, 3.45, "测段表格编辑（Edit Site Table）", ha="center", fontsize=13, fontweight="bold")

    steps = [
        ("① 打开表格", "测段右键\nEdit Site Table", "#2980B9"),
        ("② 批量编辑", "坐标/传感器/电极\n质量等级等", "#27AE60"),
        ("③ 保存", "Save 写回测点\n同步 TBL 等", "#E67E22"),
        ("④ 可选", "Export/Import CSV", "#8E44AD"),
    ]
    w, h = 2.0, 1.15
    y = 1.35
    xs = [0.5 + i * 2.35 for i in range(len(steps))]
    for i, ((t, s, c), x) in enumerate(zip(steps, xs)):
        box(ax, x, y, w, h, t, s, c)
        if i < len(steps) - 1:
            ax.add_patch(FancyArrowPatch(
                (x + w + 0.05, y + h / 2), (xs[i + 1] - 0.05, y + h / 2),
                arrowstyle="-|>", mutation_scale=11, color="#7F8C8D", linewidth=1.1,
            ))

    ax.text(5, 0.45,
            "适用：同一测段内多测点属性批量修改；测点改名会自动重命名数据目录并更新 Phoenix TBL",
            ha="center", fontsize=9, color="#555")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUTPUT, bbox_inches="tight", facecolor="white")
    print(f"Saved: {OUTPUT}")


if __name__ == "__main__":
    main()
