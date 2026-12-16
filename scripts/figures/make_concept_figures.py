# -*- coding: utf-8 -*-
"""说明书里“概念示意图”的生成脚本（第 2 章的原理示意图在 make_figures.py，流程图是各页里的 mermaid）。

运行:  python docs-site/scripts/figures/make_concept_figures.py
输出:  docs-site/source/_static/images/fig/<名字>.svg 和 .pdf，页面里用 ``{figure} .../<名字>.*`` 引用。

图里的数据都是按简单模型模拟或人为构造的，只用来说明概念，不是实测数据。
配色和保存函数沿用 make_figures.py；改了脚本要重新运行，并在说明书里核对图注。
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle

from make_figures import (AMBER, AMBER_L, BLUE, BLUE_L, GREEN, GREEN_L, GREY, GREY_L, INK, PURPLE, RED, RED_L, XY_RED,
                          YX_BLUE, arrow, box, save)


def canvas(w, h):
    """一张 w×h 个单位（约等于英寸）的空白画布，后面的坐标都按这个单位写。"""
    fig, ax = plt.subplots(figsize=(w * 0.95, h * 0.95))
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig, ax


def plain_axes(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_xticks([])
    ax.set_yticks([])


# ---------------------------------------------------------------------------
# 阻抗张量与曲线里的 X·Y、Y·X
# ---------------------------------------------------------------------------
def impedance_tensor():
    fig, ax = canvas(10.6, 5.8)
    ax.text(0.25, 5.62, "阻抗张量：两个电场分量与两个磁场分量之间的关系", fontsize=14.5, color=INK,
            fontweight="bold", va="center")
    x0, x1, x2 = 3.1, 5.15, 7.2
    yb, ym, yt = 2.7, 3.7, 4.7
    ax.text(x0 - 0.15, yt + 0.08, "E = Z · H", fontsize=15, color=INK, fontweight="bold", ha="right", va="bottom")
    for xc, label in (((x0 + x1) / 2, "Hx（南北向磁场）"), ((x1 + x2) / 2, "Hy（东西向磁场）")):
        ax.text(xc, yt + 0.08, label, fontsize=12.5, color=INK, ha="center", va="bottom")
    for yc, label in (((ym + yt) / 2, "Ex（南北向电场）"), ((yb + ym) / 2, "Ey（东西向电场）")):
        ax.text(x0 - 0.15, yc, label, fontsize=12.5, color=INK, ha="right", va="center")
    cells = [
        (x0, ym, "Zxx", GREY_L, "#AEB8C2", GREY),
        (x1, ym, "Zxy", RED_L, XY_RED, "#6B1F17"),
        (x0, yb, "Zyx", "#E3EAF9", YX_BLUE, "#14306F"),
        (x1, yb, "Zyy", GREY_L, "#AEB8C2", GREY),
    ]
    cw, ch = x1 - x0, yt - ym
    for xa, ya, name, fc, ec, tc in cells:
        ax.add_patch(FancyBboxPatch((xa + 0.04, ya + 0.04), cw - 0.08, ch - 0.08,
                                    boxstyle="round,pad=0.02,rounding_size=0.1", fc=fc, ec=ec, lw=1.8, zorder=3))
        ax.text(xa + cw / 2, ya + ch / 2, name, fontsize=18, color=tc, ha="center", va="center", zorder=4)
    ax.plot([x2 + 0.45], [ym + ch / 2], marker="o", color=XY_RED, ms=10, ls="none", zorder=5)
    ax.text(x2 + 0.72, ym + ch / 2, "X·Y 曲线：由 Zxy 算出", fontsize=12.5, color=INK, va="center")
    ax.plot([x2 + 0.45], [yb + ch / 2], marker="s", color=YX_BLUE, ms=9.5, ls="none", zorder=5)
    ax.text(x2 + 0.72, yb + ch / 2, "Y·X 曲线：由 Zyx 算出", fontsize=12.5, color=INK, va="center")

    box(ax, (0.25, 0.3), 10.1, 2.1, "", "white", GREY_L, lw=1.2)
    notes = [
        (1.95, "Zxy", "Ex 随 Hy 的变化 → ρxy、φxy（软件里的 X·Y，红色圆点）", INK),
        (1.47, "Zyx", "Ey 随 Hx 的变化 → ρyx、φyx（软件里的 Y·X，蓝色方块）", INK),
        (0.99, "Zxx、Zyy", "电场与同向磁场的关系，一维情况下为零，这时两个方向的视电阻率曲线重合", INK),
        (0.52, "换算", "每个元素：ρ = |Z|² / (ω μ₀)，φ 是 Z 的幅角", GREY),
    ]
    for y, head, text, color in notes:
        ax.text(0.5, y, head, fontsize=12.5, color=BLUE, fontweight="bold", va="center")
        ax.text(1.65, y, text, fontsize=12, color=color, va="center")
    save(fig, "impedance_tensor")


# ---------------------------------------------------------------------------
# 稳健估计：离群的频谱权重小
# ---------------------------------------------------------------------------
def robust_estimation():
    rng = np.random.default_rng(5)
    n = 70
    x = rng.standard_normal(n)
    y = 0.8 * x + 0.32 * rng.standard_normal(n)
    ox = rng.uniform(0.3, 1.9, 7)
    oy = rng.uniform(2.1, 3.2, 7)
    xs = np.concatenate([x, ox])
    ys = np.concatenate([y, oy])

    def fit(w):
        a = np.vstack([xs, np.ones_like(xs)]).T * np.sqrt(w)[:, None]
        return np.linalg.lstsq(a, ys * np.sqrt(w), rcond=None)[0]

    k_ls = fit(np.ones_like(xs))
    w = np.ones_like(xs)
    for _ in range(40):
        k = fit(w)
        res = ys - (k[0] * xs + k[1])
        scale = 1.4826 * np.median(np.abs(res - np.median(res)))
        u = np.abs(res) / scale
        w = np.where(u <= 1.345, 1.0, 1.345 / np.maximum(u, 1e-9))
    k_rob = fit(w)

    fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.7))
    fig.subplots_adjust(left=0.07, right=0.985, top=0.88, bottom=0.15, wspace=0.14)
    grid = np.linspace(-2.7, 2.7, 10)
    for ax, title in zip(axes, ("最小二乘：每条频谱的权重都相同", "稳健估计：偏离大的频谱权重小")):
        ax.plot(grid, 0.8 * grid, color=GREY, lw=1.4, ls=(0, (2, 2)), zorder=2)
        ax.set_xlim(-2.9, 2.9)
        ax.set_ylim(-2.5, 3.9)
        plain_axes(ax)
        ax.set_xlabel("磁场 Hy（某一个频点；每个点是一段的频谱）", fontsize=12)
        ax.set_ylabel("电场 Ex", fontsize=12)
        ax.set_title(title, fontsize=13.5, color=INK, loc="left", fontweight="bold")
    axes[0].scatter(x, y, s=26, color=BLUE, alpha=0.75, lw=0, zorder=3)
    axes[0].scatter(ox, oy, s=46, color=RED, marker="x", lw=2.2, zorder=4)
    axes[0].plot(grid, k_ls[0] * grid + k_ls[1], color=RED, lw=2.8, ls=(0, (6, 3)), zorder=5)
    axes[0].annotate("被离群的频谱带偏", xy=(0.9, k_ls[0] * 0.9 + k_ls[1]), xytext=(-2.6, 3.0), fontsize=12,
                     color=RED, arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.5))
    axes[0].legend(handles=[Line2D([], [], color=RED, marker="x", ls="none", ms=9, lw=2, label="离群的频谱（受噪声污染）"),
                            Line2D([], [], color=RED, lw=2.6, ls=(0, (6, 3)), label="最小二乘拟合的结果"),
                            Line2D([], [], color=GREY, lw=1.4, ls=(0, (2, 2)), label="主体数据遵循的关系")],
                   loc="lower right", fontsize=11.5, frameon=False)
    sizes = 10 + 60 * w[n:]
    axes[1].scatter(x, y, s=26, color=BLUE, alpha=0.75, lw=0, zorder=3)
    axes[1].scatter(ox, oy, s=sizes, color=RED, marker="x", lw=1.2, alpha=0.45, zorder=4)
    axes[1].plot(grid, k_rob[0] * grid + k_rob[1], color=GREEN, lw=2.8, zorder=5)
    axes[1].annotate("权重小，几乎不起作用", xy=(1.1, 2.6), xytext=(-1.0, 3.25), fontsize=12, color=GREY,
                     arrowprops=dict(arrowstyle="-|>", color=GREY, lw=1.4))
    axes[1].legend(handles=[Line2D([], [], color=GREEN, lw=2.8, label="稳健估计的结果"),
                            Line2D([], [], color=GREY, lw=1.4, ls=(0, (2, 2)), label="主体数据遵循的关系")],
                   loc="lower right", fontsize=11.5, frameon=False)
    save(fig, "robust_estimation")


# ---------------------------------------------------------------------------
# 马氏距离：按数据自身的分布形状量远近
# ---------------------------------------------------------------------------
def mahalanobis():
    rng = np.random.default_rng(8)
    a = rng.standard_normal(230)
    b = 0.75 * a + 0.38 * rng.standard_normal(230)
    pts = np.vstack([a, b]).T
    mu = pts.mean(axis=0)
    evals, evecs = np.linalg.eigh(np.cov(pts.T))
    keep = np.einsum("ij,jk,ik->i", pts - mu, np.linalg.inv(np.cov(pts.T)), pts - mu) < 3.2 ** 2
    a, b = a[keep], b[keep]
    umajor = evecs[:, 1] if evals[1] > evals[0] else evecs[:, 0]
    uminor = evecs[:, 0] if evals[1] > evals[0] else evecs[:, 1]
    if umajor[0] < 0:
        umajor, uminor = -umajor, -uminor
    if uminor[1] < 0:
        uminor = -uminor
    d0 = 2.3
    a_len, b_len = d0 * np.sqrt(evals.max()), d0 * np.sqrt(evals.min())
    radius = np.sqrt(a_len * b_len)
    t = np.linspace(0, 2 * np.pi, 400)
    ring = np.vstack([np.cos(t), np.sin(t)])
    ell = mu + d0 * (evecs @ np.diag(np.sqrt(evals)) @ ring).T

    fig, ax = plt.subplots(figsize=(8.6, 5.8))
    fig.subplots_adjust(left=0.09, right=0.98, top=0.90, bottom=0.12)
    ax.add_patch(Circle(mu, radius, fill=False, ec=GREY, lw=1.8, ls=(0, (5, 4)), zorder=3))
    ax.plot(ell[:, 0], ell[:, 1], color=PURPLE, lw=2.6, zorder=4)
    ax.scatter(a, b, s=20, color=BLUE, alpha=0.55, lw=0, zorder=2)
    p_pt = mu + 0.90 * d0 * umajor
    q_pt = mu - 0.50 * d0 * uminor
    ax.plot([p_pt[0]], [p_pt[1]], marker="o", color=AMBER, ms=12, mec=INK, mew=1.0, ls="none", zorder=6)
    ax.plot([q_pt[0]], [q_pt[1]], marker="s", color=RED, ms=11, mec=INK, mew=1.0, ls="none", zorder=6)
    ax.annotate("P：沿着数据分布的长轴偏出去\n欧氏距离大，马氏距离正常", xy=p_pt, xytext=(p_pt[0] + 1.45, p_pt[1] + 1.55),
                fontsize=12, color="#6B4A00", ha="center", linespacing=1.5,
                arrowprops=dict(arrowstyle="-|>", color=GREY, lw=1.4))
    ax.annotate("Q：沿着短轴只偏了一点\n欧氏距离不大，马氏距离已经超出", xy=q_pt, xytext=(q_pt[0] + 1.45, q_pt[1] - 1.45),
                fontsize=12, color="#6B1F17", ha="center", linespacing=1.5,
                arrowprops=dict(arrowstyle="-|>", color=GREY, lw=1.4))
    ax.set_xlim(-3.4, 5.3)
    ax.set_ylim(-3.6, 3.9)
    plain_axes(ax)
    ax.set_xlabel("参数 A（例如相干度）", fontsize=12.5)
    ax.set_ylabel("参数 B（例如残差）", fontsize=12.5)
    ax.set_title("马氏距离：按数据自身的分布形状量远近", fontsize=14, color=INK, loc="left", fontweight="bold")
    ax.legend(handles=[Line2D([], [], color=PURPLE, lw=2.6, label="马氏距离相同的一条线（随分布形状拉长）"),
                       Line2D([], [], color=GREY, lw=1.8, ls=(0, (5, 4)), label="欧氏距离相同的一个圆"),
                       Line2D([], [], color=BLUE, marker="o", ls="none", ms=7, alpha=0.7, label="大多数频谱")],
              loc="upper left", fontsize=11.5, frameon=False)
    save(fig, "mahalanobis")


# ---------------------------------------------------------------------------
# 清洗加权在数据层面做什么
# ---------------------------------------------------------------------------
def clean_weighting():
    rng = np.random.default_rng(12)
    n = 120
    ex = rng.standard_normal(n) * 0.5
    ey = 0.35 * ex + rng.standard_normal(n) * 0.47
    thr = 1.6
    corners = [(2.0, -1.95), (2.15, 1.9), (-2.25, 2.05), (-1.95, -2.2), (2.5, 2.45)]
    arms = [(2.05, 0.55), (-0.6, 1.95), (0.45, -2.05)]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 5.2), gridspec_kw=dict(width_ratios=[1.25, 1.0]))
    fig.subplots_adjust(left=0.075, right=0.985, top=0.88, bottom=0.24, wspace=0.2)
    lim = 2.95
    for sx in (thr, -thr):
        for sy in (thr, -thr):
            w_, h_ = lim - thr, lim - thr
            ax1.add_patch(Rectangle((sx, sy), w_ if sx > 0 else -w_, h_ if sy > 0 else -h_, fc=RED_L, ec="none",
                                    alpha=0.8, zorder=1))
    for v in (thr, -thr):
        ax1.axvline(v, color=GREY, lw=1.3, ls=(0, (5, 4)), zorder=2)
        ax1.axhline(v, color=GREY, lw=1.3, ls=(0, (5, 4)), zorder=2)
    ax1.scatter(ex, ey, s=26, color=BLUE, alpha=0.75, lw=0, zorder=3)
    ax1.scatter([p[0] for p in arms], [p[1] for p in arms], s=58, color=AMBER, edgecolor=INK, lw=0.8, zorder=5)
    ax1.scatter([p[0] for p in corners], [p[1] for p in corners], s=70, color=RED, marker="x", lw=2.4, zorder=5)
    ax1.set_xlim(-lim, lim)
    ax1.set_ylim(-lim, lim)
    plain_axes(ax1)
    ax1.set_xlabel("Ex 偏离参考曲线的程度", fontsize=12.5)
    ax1.set_ylabel("Ey 偏离参考曲线的程度", fontsize=12.5)
    ax1.set_title("清洗：两个电道同时偏离过大才剔除", fontsize=13.5, color=INK, loc="left", fontweight="bold")
    fig.legend(handles=[Line2D([], [], color=BLUE, marker="o", ls="none", ms=7, alpha=0.8, label="保留的频谱"),
                        Line2D([], [], color=AMBER, marker="o", ls="none", ms=8, mec=INK, label="只偏一道：保留"),
                        Line2D([], [], color=RED, marker="x", ls="none", ms=8, lw=2.2,
                               label="两个电道同时偏离过大：剔除"),
                        Line2D([], [], color=GREY, lw=1.3, ls=(0, (5, 4)), label="偏离过大的分界线（由清洗强度决定）")],
               loc="lower left", bbox_to_anchor=(0.075, 0.0), ncol=2, fontsize=10.5, frameon=False, columnspacing=1.6)

    d = np.linspace(0, 4, 500)
    wgt = np.where(d <= 1.0, 1.0, 1.0 / np.maximum(d, 1e-9))
    ax2.plot(d, wgt, color=GREEN, lw=2.8, zorder=4)
    ax2.axvline(1.0, color=GREY, lw=1.3, ls=(0, (5, 4)), zorder=2)
    for dd in (0.5, 1.25, 2.0, 3.2):
        ax2.plot([dd], [1.0 if dd <= 1 else 1.0 / dd], marker="o", color=INK, ms=7, mec="white", zorder=5)
    ax2.set_xlim(0, 4.1)
    ax2.set_ylim(0, 1.28)
    ax2.set_yticks([0, 0.5, 1.0])
    ax2.set_xticks([])
    ax2.tick_params(labelsize=11.5)
    for s in ("top", "right"):
        ax2.spines[s].set_visible(False)
    ax2.set_xlabel("频谱离参考曲线的距离", fontsize=12.5)
    ax2.set_ylabel("权重", fontsize=12.5)
    ax2.set_title("加权：离参考曲线越远，权重越小", fontsize=13.5, color=INK, loc="left", fontweight="bold")
    ax2.text(0.5, 1.07, "分界点以内：权重 = 1", fontsize=12, color=GREEN, ha="center", va="bottom", fontweight="bold")
    ax2.text(1.95, 0.03, "越远，权重越小\n（例如约 0.8、0.5、0.3）", fontsize=11.5, color=GREY, ha="center",
             va="bottom", linespacing=1.5)
    save(fig, "clean_weighting")


# ---------------------------------------------------------------------------
# FC 文件：每个频点 × 每一段 的复数频谱
# ---------------------------------------------------------------------------
def fc_structure():
    fig, ax = canvas(10.2, 6.0)
    ax.text(0.25, 5.82, "FC 文件：每个频点上、每一段的复数频谱", fontsize=14.5, color=INK, fontweight="bold",
            va="center")
    # 左边：时间序列切成许多段
    tx0, tx1, ty, amp = 0.35, 3.05, 3.35, 0.5
    rng = np.random.default_rng(3)
    n = 512
    sig = np.sin(2 * np.pi * 9 * np.arange(n) / 128) + 0.5 * np.sin(2 * np.pi * 23 * np.arange(n) / 128) \
        + 0.35 * rng.standard_normal(n)
    sig = sig / np.abs(sig).max()
    for k in range(6):
        a_ = tx0 + (tx1 - tx0) * k / 6
        b_ = tx0 + (tx1 - tx0) * (k + 1) / 6
        ax.add_patch(Rectangle((a_, ty - amp * 1.5), b_ - a_, amp * 3, fc=BLUE_L if k % 2 == 0 else GREEN_L,
                               ec="white", lw=1.0, zorder=1))
    ax.plot(np.linspace(tx0, tx1, n), ty + amp * sig, color=INK, lw=0.9, zorder=3)
    ax.text((tx0 + tx1) / 2, ty + amp * 1.75, "时间序列（一个通道）", fontsize=12, color=INK, ha="center",
            va="bottom")
    ax.text((tx0 + tx1) / 2, ty - amp * 1.75, "切成许多段（窗），每段做一次 FFT", fontsize=12, color=GREY,
            ha="center", va="top")
    arrow(ax, (tx1 + 0.12, ty), (3.62, ty), color=GREY, lw=2.0, ms=18)

    # 右边：频点 × 段 的表格（段 1 在最上面一行）
    x0, y0, cw, ch, ncol, nrow = 4.35, 1.5, 0.78, 0.5, 6, 6
    col = 2  # 高亮的一个频点
    ax.add_patch(FancyBboxPatch((x0 + col * cw - 0.07, y0 - 0.07), cw + 0.14, nrow * ch + 0.14,
                                boxstyle="round,pad=0.02,rounding_size=0.08", fc=AMBER_L, ec=AMBER, lw=1.6, zorder=2))
    ax.text(x0 + col * cw + cw / 2, y0 - 0.16, "一个频点", fontsize=12.5, color="#6B4A00", ha="center", va="top",
            fontweight="bold")
    removed = {(1, col), (4, col)}
    for r in range(nrow):
        y = y0 + (nrow - 1 - r) * ch
        for c in range(ncol):
            fc_, ec_ = "white", "#AEB8C2"
            if (r, c) in removed:
                fc_, ec_ = GREY_L, "#C3CDD8"
            elif c == col:
                fc_, ec_ = "white", AMBER
            ax.add_patch(Rectangle((x0 + c * cw + 0.03, y + 0.03), cw - 0.06, ch - 0.06, fc=fc_, ec=ec_,
                                   lw=1.1, zorder=3))
            if (r, c) in removed:
                ax.text(x0 + c * cw + cw / 2, y + ch / 2, "×", fontsize=15, color="#8592A0", ha="center",
                        va="center", zorder=4)
        label = "段 %d" % (r + 1) if r < nrow - 1 else "段 ……"
        ax.text(x0 - 0.12, y + ch / 2, label, fontsize=12.5, color=INK, ha="right", va="center")
    for c in range(ncol):
        label = "f%d" % (c + 1) if c < ncol - 1 else "……"
        ax.text(x0 + c * cw + cw / 2, y0 + nrow * ch + 0.12, label, fontsize=12.5, color=INK, ha="center",
                va="bottom")
    ax.text(x0 + ncol * cw / 2, y0 + nrow * ch + 0.46, "频点（每个格子：这一段在这个频率上的复数频谱）", fontsize=12,
            color=GREY, ha="center", va="bottom")
    xr = x0 + ncol * cw + 0.25
    ax.text(xr, y0 + 4.5 * ch, "被剔除的段\n不参与这个频点的估计", fontsize=12, color=GREY,
            va="center", linespacing=1.5)
    arrow(ax, (xr - 0.05, y0 + 4.5 * ch), (x0 + col * cw + cw + 0.05, y0 + 4.5 * ch), color=GREY, lw=1.3, ms=12)
    ax.text(xr, y0 + 1.5 * ch, "估计：用保留下来的段\n算出这个频点的阻抗", fontsize=12,
            color=GREY, va="center", linespacing=1.5)
    arrow(ax, (xr - 0.05, y0 + 1.5 * ch), (x0 + col * cw + cw + 0.05, y0 + 1.5 * ch), color=GREY, lw=1.3, ms=12)

    box(ax, (0.25, 0.2), 9.7, 0.62, "", "white", GREY_L, lw=1.2)
    ax.text(0.45, 0.51, "每个通道（Ex、Ey、Hx、Hy、Hz）各有一张这样的表，合起来存成 测点名.STFC，就是 FC 文件。",
            fontsize=12, color=INK, va="center")
    save(fig, "fc_structure")


# ---------------------------------------------------------------------------
# 标定（系统响应）做什么
# ---------------------------------------------------------------------------
def calibration():
    fig = plt.figure(figsize=(10.2, 4.9))
    ax_a = fig.add_axes([0.065, 0.62, 0.25, 0.27])
    ax_p = fig.add_axes([0.065, 0.22, 0.25, 0.27], sharex=ax_a)
    f = np.logspace(-2, 3.3, 300)
    s = 1j * f
    resp = 1.0 / (1 + s / 60.0) ** 2  # 平坦段 + 高频端滚落, 只表示形状
    ax_a.semilogx(f, np.abs(resp), color=BLUE, lw=2.2)
    ax_p.semilogx(f, np.degrees(np.angle(resp)), color=GREEN, lw=2.2)
    for a_ in (ax_a, ax_p):
        a_.set_yticks([])
        for s_ in ("top", "right"):
            a_.spines[s_].set_visible(False)
        a_.tick_params(labelsize=10.5)
        a_.grid(True, color=GREY_L, lw=0.8)
    plt.setp(ax_a.get_xticklabels(), visible=False)
    ax_a.set_ylabel("幅值（相对）", fontsize=11.5)
    ax_p.set_ylabel("相位（°）", fontsize=11.5)
    ax_p.set_xlabel("频率（对数坐标）", fontsize=11.5)
    fig.text(0.065, 0.95, "标定文件：每个通道的\n幅值、相位两条曲线", fontsize=13, color=INK, fontweight="bold",
             va="top", linespacing=1.4)

    ax = fig.add_axes([0.35, 0.03, 0.63, 0.94])
    ax.set_xlim(0, 6.85)
    ax.set_ylim(0, 4.8)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.text(0.0, 4.62, "标定做什么", fontsize=13.5, color=INK, fontweight="bold", va="center")
    box(ax, (0.0, 3.0), 1.85, 0.95, "原始记录\n仪器记下的原始数值", GREY_L, "#AEB8C2", fs=11.5, tc="#33414E")
    box(ax, (2.3, 3.0), 1.95, 0.95, "乘以系统响应\n（来自标定文件）", BLUE_L, BLUE, fs=11.5)
    box(ax, (4.7, 3.0), 1.9, 0.95, "物理单位\n电场 mV/km、磁场 nT", GREEN_L, GREEN, fs=11.5)
    arrow(ax, (1.9, 3.475), (2.25, 3.475), color=GREY, lw=2.0)
    arrow(ax, (4.3, 3.475), (4.65, 3.475), color=GREY, lw=2.0)
    box(ax, (0.0, 0.5), 6.6, 2.0, "", "white", GREY_L, lw=1.2)
    ax.text(0.25, 2.1, "标定找错时会怎样", fontsize=12.5, color=RED, fontweight="bold", va="center")
    ax.text(0.25, 1.45, "电场的幅值差 k 倍，视电阻率就差 k² 倍（磁场同理）；\n相位差多少度，阻抗相位就跟着差多少度。",
            fontsize=12, color=INK, va="center", linespacing=1.6)
    ax.text(0.25, 0.78, "所以曲线整体抬高、降低或相位平移时，先检查标定文件。", fontsize=12, color=INK, va="center")
    save(fig, "calibration")


# ---------------------------------------------------------------------------
# 处理时段：FFT 实际用哪些数据
# ---------------------------------------------------------------------------
def process_window():
    fig, ax = canvas(10.2, 4.0)
    ax.text(0.25, 3.82, "处理时段：FFT 实际参与处理的时间段", fontsize=14.5, color=INK, fontweight="bold", va="center")
    t0, t1 = 2.35, 9.9
    w0, w1 = 4.3, 7.0
    for y in (2.75, 1.25):
        ax.plot([w0, w0], [y - 0.62, y + 0.62], color=PURPLE, lw=1.6, ls=(0, (5, 4)), zorder=2)
        ax.plot([w1, w1], [y - 0.62, y + 0.62], color=PURPLE, lw=1.6, ls=(0, (5, 4)), zorder=2)
    ax.text(0.25, 2.75, "连续记录", fontsize=12.5, color=INK, va="center", fontweight="bold")
    ax.add_patch(Rectangle((t0, 2.52), t1 - t0, 0.46, fc=GREY_L, ec="#AEB8C2", lw=1.2, zorder=3))
    ax.add_patch(Rectangle((w0, 2.52), w1 - w0, 0.46, fc=AMBER_L, ec=AMBER, lw=1.8, zorder=4))
    ax.text((w0 + w1) / 2, 2.75, "FFT 只用这一段", fontsize=11.5, color="#6B4A00", ha="center",
            va="center", zorder=5)
    arrow(ax, (w0, 3.42), (w1, 3.42), color=AMBER, lw=2.2, style="<|-|>", ms=13)
    ax.text((w0 + w1) / 2, 3.36, "处理开始 → 处理结束", fontsize=12, color="#6B4A00", ha="center", va="top")

    ax.text(0.25, 1.25, "分几段采集\n的记录", fontsize=12.5, color=INK, va="center", fontweight="bold", linespacing=1.4)
    segs = [(2.35, 3.6), (4.0, 5.3), (5.7, 7.0), (7.4, 8.7), (8.95, 9.9)]
    for a_, b_ in segs:
        hit = a_ < w1 and b_ > w0
        ax.add_patch(Rectangle((a_, 1.02), b_ - a_, 0.46, fc=AMBER_L if hit else GREY_L, ec=AMBER if hit else "#AEB8C2",
                               lw=1.8 if hit else 1.2, zorder=4 if hit else 3))
    ax.annotate("与时段相交的段：整段都参与\n（哪怕时段从这段中间开始）", xy=(6.4, 1.0), xytext=(6.4, 0.62),
                fontsize=11.5, color="#6B4A00", ha="center", va="top", linespacing=1.5,
                arrowprops=dict(arrowstyle="-|>", color=GREY, lw=1.3))
    ax.annotate("不相交的段：不参与", xy=(3.0, 1.0), xytext=(3.0, 0.62), fontsize=11.5, color=GREY, ha="center",
                va="top", arrowprops=dict(arrowstyle="-|>", color=GREY, lw=1.3))
    save(fig, "process_window")


# ---------------------------------------------------------------------------
# 远参考方案：每种方案用哪里的信号做参考
# ---------------------------------------------------------------------------
def remote_schemes():
    fig, ax = canvas(11.2, 6.0)
    ax.text(0.25, 5.82, "远参考方案：每种方案用哪里的信号做参考", fontsize=14.5, color=INK, fontweight="bold",
            va="center")
    box(ax, (0.3, 4.2), 4.3, 1.35, "本地测点\nEx、Ey（本地电场）\nHx、Hy（本地磁场）", BLUE_L, BLUE, fs=11.5)
    box(ax, (6.6, 4.2), 4.3, 1.35, "远参考站\nE′x、E′y（远站电场）\nH′x、H′y（远站磁场）", GREEN_L, GREEN, fs=11.5)
    arrow(ax, (4.75, 4.875), (6.45, 4.875), color=GREY, lw=1.6, style="<|-|>", ms=13)
    ax.text(5.6, 4.95, "几公里 ～ 几十公里\n时间同步", fontsize=11, color=INK, ha="center", va="bottom",
            linespacing=1.4)

    rows = [("LE", "本地电场"), ("LH", "本地磁场"), ("LEH", "本地电场 + 本地磁场"), ("RE", "远站电场"),
            ("RH", "远站磁场（默认）"), ("REH", "50 Hz 以上：远站电场；以下：远站磁场"),
            ("RELH", "50 Hz 以上：远站电场；以下：本地磁场")]
    cols = ["本地 E", "本地 H", "远站 E", "远站 H"]
    # 每行四个格子: 0 不用, 1 全部频率, 2 仅 50 Hz 及以上, 3 仅 50 Hz 以下
    table = {"LE": [1, 0, 0, 0], "LH": [0, 1, 0, 0], "LEH": [1, 1, 0, 0], "RE": [0, 0, 1, 0], "RH": [0, 0, 0, 1],
             "REH": [0, 0, 2, 3], "RELH": [0, 3, 2, 0]}
    fills = {1: (GREEN_L, GREEN), 2: (AMBER_L, AMBER), 3: ("#E3EAF9", YX_BLUE)}
    x0, y0, cw, ch = 1.6, 0.95, 1.45, 0.4
    for c, name in enumerate(cols):
        ax.text(x0 + c * cw + cw / 2, y0 + len(rows) * ch + 0.1, name, fontsize=12.5, color=INK, ha="center",
                va="bottom", fontweight="bold")
    for r, (code, desc) in enumerate(rows):
        y = y0 + (len(rows) - 1 - r) * ch
        hot = code == "RH"
        ax.text(x0 - 0.2, y + ch / 2, code, fontsize=13, color="#145A32" if hot else INK, ha="right",
                va="center", fontweight="bold" if hot else "normal")
        for c, state in enumerate(table[code]):
            fc_, ec_ = fills.get(state, ("white", "#D5DCE3"))
            ax.add_patch(Rectangle((x0 + c * cw + 0.04, y + 0.04), cw - 0.08, ch - 0.08, fc=fc_, ec=ec_, lw=1.3,
                                   zorder=3))
        ax.text(x0 + 4 * cw + 0.25, y + ch / 2, desc, fontsize=11.5, color="#145A32" if hot else GREY,
                va="center", fontweight="bold" if hot else "normal")
    ly = 0.38
    for c, (state, label) in enumerate(((1, "全部频率"), (2, "仅 50 Hz 及以上"), (3, "仅 50 Hz 以下"))):
        xa = x0 + c * 2.35
        fc_, ec_ = fills[state]
        ax.add_patch(Rectangle((xa, ly - 0.13), 0.34, 0.26, fc=fc_, ec=ec_, lw=1.3))
        ax.text(xa + 0.45, ly, label, fontsize=11.5, color=INK, va="center")
    save(fig, "remote_schemes")


if __name__ == "__main__":
    impedance_tensor()
    robust_estimation()
    mahalanobis()
    clean_weighting()
    fc_structure()
    calibration()
    process_window()
    remote_schemes()
    print("figures written")
