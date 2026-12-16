# -*- coding: utf-8 -*-
"""说明书第 2 章原理示意图的生成脚本（流程图不在这里，它们是各页里的 mermaid）。

运行:  python docs-site/scripts/figures/make_figures.py
输出:  docs-site/source/_static/images/fig/<名字>.svg（网页用）和 .pdf（PDF 用），两种格式内容相同。
       页面里用 ``{figure} .../<名字>.*`` 引用，网页取 SVG，PDF 取 PDF。

示意图里的曲线都是按简单模型算出来或人为构造的，只用来说明概念，不是实测数据。
改了脚本要重新运行，并在说明书里核对图注。
"""
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Rectangle

matplotlib.rcParams["font.family"] = ["Microsoft YaHei", "Noto Sans SC", "SimHei", "DejaVu Sans"]
matplotlib.rcParams["axes.unicode_minus"] = False
matplotlib.rcParams["pdf.fonttype"] = 42
matplotlib.rcParams["svg.fonttype"] = "none"

# 配色与流程图（source/mermaid-config.json）保持一致
INK, GREY, GREY_L = "#1F2933", "#5F7183", "#F1F3F5"
BLUE, BLUE_L = "#2F80C3", "#EAF2FB"
GREEN, GREEN_L = "#3E9A5F", "#DDF2E3"
AMBER, AMBER_L = "#D99A1B", "#FDF1D6"
PURPLE, PURPLE_L = "#8158A8", "#EDE4F5"
RED, RED_L = "#D45B4F", "#FBE3E1"
XY_RED, YX_BLUE = "#D62728", "#1F4FBF"  # 与软件里 X·Y 红色圆点、Y·X 蓝色方块一致

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                       "source", "_static", "images", "fig")


def save(fig, name):
    """同时输出 SVG 和 PDF; 两种格式同名, 页面里用 name.* 引用, 由构建器各取所需。"""
    os.makedirs(OUT_DIR, exist_ok=True)
    for ext in ("svg", "pdf"):
        fig.savefig(os.path.join(OUT_DIR, name + "." + ext), bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)


def box(ax, xy, w, h, text, fc, ec, fs=12, tc=INK, lw=1.6):
    ax.add_patch(FancyBboxPatch(xy, w, h, boxstyle="round,pad=0.02,rounding_size=0.12",
                                fc=fc, ec=ec, lw=lw, zorder=3))
    ax.text(xy[0] + w / 2, xy[1] + h / 2, text, ha="center", va="center", fontsize=fs,
            color=tc, zorder=4, linespacing=1.5)


def arrow(ax, p, q, color=GREY, lw=1.8, style="-|>", ls="-", ms=16):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=ms, color=color, lw=lw,
                                 linestyle=ls, shrinkA=0, shrinkB=0, zorder=2))


# ---------------------------------------------------------------------------
# 测站布置与五个通道（俯视）
# ---------------------------------------------------------------------------
def site_layout():
    fig, ax = plt.subplots(figsize=(9.0, 8.8))
    ax.set_xlim(-6.0, 6.8)
    ax.set_ylim(-7.2, 5.4)
    ax.set_aspect("equal")
    ax.axis("off")
    cx, cy, L = 0.0, 0.6, 3.2

    ax.add_patch(Circle((cx, cy), 4.1, fc="#FCFDFE", ec=GREY_L, lw=1.2, zorder=0))
    ax.text(-5.8, 5.25, "俯视图。本手册约定 X 为南北方向、Y 为东西方向", fontsize=12, color=GREY, va="top")

    # 电极线：X 为南北，Y 为东西；细线是电极到采集盒的连线
    ax.plot([cx, cx], [cy - L, cy + L], color=INK, lw=1.3, ls=(0, (5, 4)), zorder=1)
    ax.plot([cx - L, cx + L], [cy, cy], color=INK, lw=1.3, ls=(0, (5, 4)), zorder=1)
    for x, y in ((cx, cy + L), (cx, cy - L), (cx + L, cy), (cx - L, cy)):
        ax.plot([cx, x], [cy, y], color=GREY, lw=0.9, zorder=1)
        ax.add_patch(Circle((x, y), 0.15, fc=INK, ec="white", lw=1.2, zorder=5))

    box(ax, (cx - 0.62, cy - 0.30), 1.24, 0.60, "采集盒", BLUE_L, BLUE, fs=11.5)

    # 磁探头：Hx 沿南北，Hy 沿东西，Hz 垂直地面（圆点表示垂直纸面向外）
    ax.add_patch(FancyArrowPatch((cx - 1.75, cy - 0.75), (cx - 1.75, cy + 0.65), arrowstyle="-|>",
                                 mutation_scale=18, color=GREEN, lw=5, zorder=5))
    ax.add_patch(FancyArrowPatch((cx + 0.75, cy - 1.25), (cx + 2.15, cy - 1.25), arrowstyle="-|>",
                                 mutation_scale=18, color=GREEN, lw=5, zorder=5))
    ax.add_patch(Circle((cx + 2.1, cy + 1.2), 0.24, fc="white", ec=GREEN, lw=2.4, zorder=5))
    ax.add_patch(Circle((cx + 2.1, cy + 1.2), 0.08, fc=GREEN, ec=GREEN, zorder=6))

    ax.text(cx + 0.35, cy + L + 0.05, "Ex 电极（北）", fontsize=12.5, color=INK, va="center")
    ax.text(cx + 0.35, cy - L - 0.05, "Ex 电极（南）", fontsize=12.5, color=INK, va="center")
    ax.text(cx - L - 0.3, cy + 0.05, "Ey 电极（西）", fontsize=12.5, color=INK, va="center", ha="right")
    ax.text(cx + L + 0.3, cy + 0.05, "Ey 电极（东）", fontsize=12.5, color=INK, va="center")
    ax.text(cx - 1.75, cy + 0.95, "Hx 磁探头", fontsize=12.5, color=INK, ha="center", va="bottom")
    ax.text(cx + 2.4, cy - 1.25, "Hy 磁探头", fontsize=12.5, color=INK, va="center")
    ax.text(cx + 2.45, cy + 1.2, "Hz 磁探头", fontsize=12.5, color=INK, va="center")

    # 北与东
    arrow(ax, (5.9, 1.6), (5.9, 3.0), color=INK, lw=2.0, ms=20)
    ax.text(5.9, 3.2, "北（X）", fontsize=13.5, ha="center", va="bottom", color=INK, fontweight="bold")
    arrow(ax, (4.8, 1.6), (5.9, 1.6), color=INK, lw=2.0, ms=20)
    ax.text(5.35, 1.3, "东（Y）", fontsize=13.5, ha="center", va="top", color=INK, fontweight="bold")

    # 记录仪与电池远离测点
    box(ax, (-5.8, -4.35), 3.4, 1.0, "记录仪、电池\n放在远离测点的地方", "white", GREY, fs=11.5, tc=GREY, lw=1.2)
    ax.plot([cx - 0.62, -4.1], [cy - 0.3, -3.3], color=GREY, lw=1.4, ls=(0, (2, 2)), zorder=1)
    ax.text(-3.55, -2.35, "电缆", fontsize=11, color=GREY, ha="left", va="center", rotation=-38)

    # 说明
    box(ax, (-5.8, -7.1), 12.6, 2.05, "", "white", GREY_L, lw=1.2)
    ax.text(-5.5, -5.72, "Ex、Ey", fontsize=12.5, color=BLUE, fontweight="bold", va="center")
    ax.text(-4.1, -5.72, "电场。相邻两个电极之间的电压 ÷ 电极距；Ex 沿南北向，Ey 沿东西向",
            fontsize=12, color=INK, va="center")
    ax.text(-5.5, -6.22, "Hx、Hy", fontsize=12.5, color=GREEN, fontweight="bold", va="center")
    ax.text(-4.1, -6.22, "水平磁场探头，Hx 沿南北向、Hy 沿东西向放置", fontsize=12, color=INK, va="center")
    ax.text(-5.5, -6.72, "Hz", fontsize=12.5, color=GREEN, fontweight="bold", va="center")
    ax.text(-4.1, -6.72, "垂直地面的磁场探头（圆点表示垂直纸面向外）", fontsize=12, color=INK, va="center")
    save(fig, "site_layout")


# ---------------------------------------------------------------------------
# FFT：时间序列切成许多小段，每段得到一条频谱，再叠加平均
# ---------------------------------------------------------------------------
def fft_windows():
    rng = np.random.default_rng(11)
    fs = 256.0
    n = 1024
    t = np.arange(n) / fs
    sig = np.sin(2 * np.pi * 8.0 * t) + 0.45 * np.sin(2 * np.pi * 31.0 * t + 0.6) + 0.30 * rng.standard_normal(n)
    win, hop = 128, 64
    starts = np.arange(0, n - win + 1, hop)

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9.4, 6.8), gridspec_kw=dict(height_ratios=[1.3, 1.0]))
    fig.subplots_adjust(left=0.085, right=0.985, top=0.93, bottom=0.09, hspace=0.45)

    for k, s in enumerate(starts):
        ax1.axvspan(s / fs, (s + win) / fs, color=BLUE_L if k % 2 == 0 else GREEN_L, alpha=0.75, lw=0, zorder=0)
    for s in starts:
        ax1.axvline(s / fs, color=GREY, lw=0.8, zorder=1)
        ax1.axvline((s + win) / fs, color=GREY, lw=0.8, zorder=1)
    ax1.plot(t, sig, color=INK, lw=0.9, zorder=3)
    ax1.set_xlim(t[0], t[-1])
    m = np.abs(sig).max()
    ax1.set_ylim(-1.9 * m, 1.55 * m)
    ax1.set_yticks([])
    ax1.set_xlabel("时间", fontsize=12.5)
    ax1.set_ylabel("一个通道的\n时间序列（如 Ex）", fontsize=12.5)
    ax1.set_title("上：把连续记录切成许多互相重叠的小段（窗）", fontsize=13.5, color=INK, loc="left")
    for s in ("top", "right"):
        ax1.spines[s].set_visible(False)
    ax1.tick_params(labelsize=11.5)
    for k in range(3):
        ax1.text((starts[k] + win / 2) / fs, m * (1.38 if k % 2 == 0 else 1.12), "第 %d 段" % (k + 1), fontsize=11.5,
                 color=INK, ha="center", va="center", bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=GREY_L))
    ax1.text((starts[-1] + win / 2) / fs, m * 1.25, "最后一段", fontsize=11.5, color=INK, ha="center", va="center",
             bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=GREY_L))
    ax1.text((starts[4] + win / 2) / fs, m * 1.25, "……", fontsize=14, color=GREY, ha="center", va="center")

    # 窗长与重叠率：标在波形下方的空白处
    y1, y2 = -1.32 * m, -1.72 * m
    arrow(ax1, (starts[1] / fs, y1), ((starts[1] + win) / fs, y1), color=AMBER, lw=2.4, style="<|-|>", ms=13)
    ax1.text((starts[1] + win) / fs + 0.04, y1, "窗长：每一段的点数", fontsize=12, color="#6B4A00", va="center")
    arrow(ax1, (starts[2] / fs, y2), ((starts[1] + win) / fs, y2), color=PURPLE, lw=2.4, style="<|-|>", ms=13)
    ax1.text((starts[1] + win) / fs + 0.04, y2, "重叠率：相邻两段重叠部分占一段的比例", fontsize=12, color="#3F2358",
             va="center")

    # 下图：各段的振幅谱与平均
    hann = np.hanning(win)
    freqs = np.fft.rfftfreq(win, 1 / fs)
    amps = []
    for s in starts:
        seg = sig[s:s + win]
        amps.append(np.abs(np.fft.rfft((seg - seg.mean()) * hann)) / win * 2)
    amps = np.array(amps)
    keep = (freqs >= 1.5) & (freqs <= 128)
    mean_amp = amps[:, keep].mean(axis=0)
    top = amps[:, keep].max() * 1.25
    for k in range(4):
        ax2.plot(freqs[keep], amps[k][keep], color=GREY, lw=1.1, alpha=0.85, zorder=2)
    ax2.plot(freqs[keep], mean_amp, color=BLUE, lw=3.2, zorder=4)
    ax2.set_xscale("log")
    ax2.set_xlim(1.5, 128)
    ax2.set_ylim(0, top)
    ax2.set_xlabel("频率（对数坐标）", fontsize=12.5)
    ax2.set_ylabel("振幅", fontsize=12.5)
    ax2.set_title("下：每段做傅里叶变换各得一条频谱，再按频点叠加平均", fontsize=13.5, color=INK, loc="left")
    for s in ("top", "right"):
        ax2.spines[s].set_visible(False)
    ax2.tick_params(labelsize=11.5)
    ax2.plot([], [], color=GREY, lw=1.1, label="某一段的频谱（细线，带随机起伏）")
    ax2.plot([], [], color=BLUE, lw=3.2, label="所有段叠加平均（粗线，稳定）")
    ax2.legend(loc="upper left", fontsize=12, frameon=False)
    peak8 = mean_amp[np.argmin(np.abs(freqs[keep] - 8))]
    ax2.annotate("8 Hz 的信号", xy=(8, peak8), xytext=(2.4, peak8 * 0.6), fontsize=12, color=INK,
                 arrowprops=dict(arrowstyle="-|>", color=GREY, lw=1.3))
    ax2.annotate("31 Hz 的信号", xy=(31.5, 0.2), xytext=(44, peak8 * 0.52), fontsize=12, color=INK,
                 arrowprops=dict(arrowstyle="-|>", color=GREY, lw=1.3))
    save(fig, "fft_windows")


# ---------------------------------------------------------------------------
# 远参考原理
# ---------------------------------------------------------------------------
def remote_reference():
    fig, ax = plt.subplots(figsize=(9.6, 7.6))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 9.8)
    ax.axis("off")

    ax.add_patch(FancyBboxPatch((0.15, 8.65), 11.7, 1.0, boxstyle="round,pad=0.02,rounding_size=0.12",
                                fc=AMBER_L, ec=AMBER, lw=1.4))
    ax.text(6.0, 9.15, "同一个天然电磁场信号（远处来的平面波，两站都能收到）", fontsize=13, color="#6B4A00",
            ha="center", va="center", fontweight="bold")

    def site(cxx, title, fc, ec):
        ax.add_patch(FancyBboxPatch((cxx - 1.95, 3.05), 3.9, 4.3, boxstyle="round,pad=0.02,rounding_size=0.18",
                                    fc=fc, ec=ec, lw=1.8))
        ax.text(cxx, 6.95, title, fontsize=14.5, color=ec, ha="center", va="center", fontweight="bold")
        ax.add_patch(Rectangle((cxx - 0.38, 5.35), 0.76, 0.5, fc="white", ec=ec, lw=1.4, zorder=3))
        ax.plot([cxx - 1.1, cxx + 1.1], [5.6, 5.6], color=INK, lw=1.0, ls=(0, (4, 3)))
        ax.plot([cxx, cxx], [4.75, 6.45], color=INK, lw=1.0, ls=(0, (4, 3)))
        ax.text(cxx, 5.6, "测点", fontsize=10.5, color=INK, ha="center", va="center", zorder=4)
        arrow(ax, (cxx, 8.6), (cxx, 7.42), color=AMBER, lw=2.4, ms=18)

    site(2.95, "本地测点", BLUE_L, BLUE)
    site(9.05, "远参考站", GREEN_L, GREEN)
    ax.text(2.95, 4.15, "E = Z·H + n", fontsize=15, color=INK, ha="center", va="center")
    ax.text(2.95, 3.5, "信号 Z·H  +  本地噪声 n", fontsize=12.5, color=INK, ha="center", va="center")
    ax.text(9.05, 4.15, "R = H′ + m", fontsize=15, color=INK, ha="center", va="center")
    ax.text(9.05, 3.5, "信号 H′  +  远处噪声 m", fontsize=12.5, color=INK, ha="center", va="center")

    arrow(ax, (4.98, 5.4), (7.02, 5.4), color=GREY, lw=1.6, style="<|-|>", ms=13)
    ax.text(6.0, 5.68, "几公里 ～ 几十公里", fontsize=12.5, color=INK, ha="center", va="bottom")
    ax.text(6.0, 5.12, "噪声 n 与 m\n互不相关", fontsize=12.5, color=GREEN, ha="center", va="top",
            linespacing=1.5, fontweight="bold")

    ax.add_patch(FancyBboxPatch((0.25, 0.9), 3.5, 0.95, boxstyle="round,pad=0.02,rounding_size=0.12",
                                fc=RED_L, ec=RED, lw=1.4))
    ax.text(2.0, 1.375, "附近的噪声源\n工厂、电力线……", fontsize=12, color="#6B1F17", ha="center", va="center",
            linespacing=1.4)
    arrow(ax, (2.45, 1.9), (2.9, 2.98), color=RED, lw=2.0, ls=(0, (3, 2)), ms=17)
    ax.text(3.1, 2.45, "污染本地测点", fontsize=11.5, color=RED, ha="left", va="center")

    ax.add_patch(FancyBboxPatch((4.9, 0.25), 6.95, 2.1, boxstyle="round,pad=0.02,rounding_size=0.14",
                                fc=PURPLE_L, ec=PURPLE, lw=1.6))
    ax.text(8.375, 1.3, "用远参考站的磁场 R 代替本地磁场 H 做参考，\n交叉项里的本地噪声 n 平均后为零，\n阻抗估计不再被本地噪声带偏",
            fontsize=12.5, color="#3F2358", ha="center", va="center", linespacing=1.55)
    arrow(ax, (9.05, 3.0), (9.05, 2.42), color=PURPLE, lw=2.2, ms=17)
    arrow(ax, (4.4, 3.0), (5.6, 2.42), color=PURPLE, lw=2.2, ms=17)
    save(fig, "remote_reference")


# ---------------------------------------------------------------------------
# 两层大地模型的视电阻率与相位（用来画“好曲线 / 坏曲线”）
# ---------------------------------------------------------------------------
def layered_response(freq, rho1, d1, rho2, mu=4e-7 * np.pi):
    """两层大地模型地面阻抗的视电阻率与相位（度；均匀半空间为 45°）。"""
    omega = 2 * np.pi * np.asarray(freq, dtype=float)
    k1 = np.sqrt(1j * omega * mu / rho1)
    k2 = np.sqrt(1j * omega * mu / rho2)
    z01, z02 = -1j * omega * mu / k1, -1j * omega * mu / k2
    refl = (z01 - z02) / (z01 + z02)
    r = np.exp(-2 * k1 * d1)
    z = z01 * (1 - refl * r) / (1 + refl * r)
    phase = np.degrees(np.angle(z)) + 180.0
    return np.abs(z) ** 2 / (omega * mu), np.where(phase > 180.0, phase - 360.0, phase)


def curves_good_bad():
    f = np.logspace(-2, 4, 70)
    rho1, d1, rho2 = 300.0, 2000.0, 30.0
    rho_xy, phs_xy = layered_response(f, rho1 * 1.25, d1, rho2)
    rho_yx, phs_yx = layered_response(f, rho1 * 0.8, d1 * 1.05, rho2)
    dead = (f > 8e2) & (f < 6e3)

    def near(freq):
        return int(np.argmin(np.abs(f - freq)))

    def noisify(rho, phs, level, seed):
        r = np.random.default_rng(seed)
        rho_n = rho * np.exp(r.standard_normal(f.size) * level)
        phs_n = phs + r.standard_normal(f.size) * 40.0 * level
        rho_n[dead] *= np.exp(r.standard_normal(dead.sum()) * 0.42)
        phs_n[dead] += r.standard_normal(dead.sum()) * 26.0
        return rho_n, phs_n

    bad_xy = list(noisify(rho_xy, phs_xy, 0.16, 6))
    bad_yx = list(noisify(rho_yx, phs_yx, 0.19, 7))
    # 几处明显的问题点：孤立的跳点、相位跳出 0°～90°
    jump = near(14.0)
    bad_xy[0][jump] *= 3.6
    bad_yx[0][near(150.0)] *= 0.22
    bad_xy[1][near(1.1e4)] = 106.0
    bad_yx[1][near(2.6e3)] = -14.0

    fig, axes = plt.subplots(2, 2, figsize=(10.6, 7.0), sharex="col", gridspec_kw=dict(height_ratios=[1.25, 1.0]))
    fig.subplots_adjust(left=0.08, right=0.985, top=0.90, bottom=0.1, wspace=0.16, hspace=0.08)
    sets = [
        (axes[:, 0], "形态合理的曲线", GREEN, (rho_xy, phs_xy, rho_yx, phs_yx), False),
        (axes[:, 1], "有问题的曲线", RED, (bad_xy[0], bad_xy[1], bad_yx[0], bad_yx[1]), True),
    ]
    for (axr, axp), title, color, (rxy, pxy, ryx, pyx), bad in sets:
        e_rho = 0.06 if not bad else 0.20
        e_phs = 2.0 if not bad else 8.0
        axr.errorbar(f, rxy, yerr=np.abs(rxy) * e_rho, fmt="o-", color=XY_RED, ms=4.5, lw=1.6, capsize=2,
                     elinewidth=0.9, label="X·Y（ρxy / φxy）")
        axr.errorbar(f, ryx, yerr=np.abs(ryx) * e_rho, fmt="s-", color=YX_BLUE, ms=4.2, lw=1.6, capsize=2,
                     elinewidth=0.9, label="Y·X（ρyx / φyx）")
        axp.errorbar(f, np.clip(pxy, -28, 118), yerr=e_phs, fmt="o-", color=XY_RED, ms=4.5, lw=1.6, capsize=2,
                     elinewidth=0.9)
        axp.errorbar(f, np.clip(pyx, -28, 118), yerr=e_phs, fmt="s-", color=YX_BLUE, ms=4.2, lw=1.6, capsize=2,
                     elinewidth=0.9)
        for ax in (axr, axp):
            ax.set_xscale("log")
            ax.grid(True, which="major", color=GREY_L, lw=0.9)
            ax.tick_params(labelsize=11.5)
            for s in ("top", "right"):
                ax.spines[s].set_visible(False)
        axr.set_yscale("log")
        axr.set_ylim(3, 3000)
        axr.invert_xaxis()  # 与软件一致：频率向右递减
        axp.set_ylim(-30, 120)
        axp.set_yticks([0, 30, 60, 90])
        axp.axhspan(0, 90, color=BLUE_L, alpha=0.45, lw=0)
        axp.set_xlabel("频率（Hz）；向右递减，右边周期更长、探测更深", fontsize=11.5)
        axr.set_title(title, fontsize=14.5, color=color, fontweight="bold", loc="left")
        axr.set_ylabel("视电阻率 ρa（Ω·m）", fontsize=12.5)
        axp.set_ylabel("相位 φ（°）", fontsize=12.5)
    axes[0, 0].legend(loc="lower left", fontsize=11.5, frameon=False)
    axes[0, 0].text(0.04, 0.95, "连续、平滑，两个方向互相吻合\n误差棒短，相位平稳地落在 0°～90°",
                    transform=axes[0, 0].transAxes, fontsize=12, color=GREEN, va="top", linespacing=1.5,
                    fontweight="bold")
    axes[0, 1].annotate("脱节、忽高忽低", xy=(2e3, 300), xytext=(3.0e1, 1500), fontsize=12, color=RED, ha="center",
                        arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.6))
    axes[0, 1].annotate("孤立的跳点", xy=(14.0, bad_xy[0][jump]), xytext=(0.12, 1500), fontsize=12, color=RED,
                        ha="center", arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.6))
    axes[1, 1].annotate("相位跳出 0°～90°", xy=(1.1e4, 106), xytext=(3.0, 112), fontsize=12, color=RED, ha="center",
                        arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.6))
    axes[1, 0].text(0.04, 0.08, "浅蓝带：0°～90°", transform=axes[1, 0].transAxes, fontsize=11, color=GREY)
    save(fig, "curves_good_bad")


# ---------------------------------------------------------------------------
# 趋肤深度
# ---------------------------------------------------------------------------
def skin_depth():
    f = np.logspace(-3, 3, 300)
    fig, ax = plt.subplots(figsize=(8.6, 5.4))
    fig.subplots_adjust(left=0.105, right=0.975, top=0.9, bottom=0.12)
    styles = [(10.0, "10 Ω·m（沉积岩）", XY_RED, "o"), (100.0, "100 Ω·m（中等）", YX_BLUE, "s"),
              (1000.0, "1000 Ω·m（基岩）", GREEN, "^")]
    for rho, label, color, mk in styles:
        ax.plot(f, 0.503 * np.sqrt(rho / f), color=color, lw=2.6, label=label)
        for ff in (0.01, 0.1, 1, 10, 100):
            ax.plot([ff], [0.503 * np.sqrt(rho / ff)], marker=mk, color=color, ms=7,
                    markeredgecolor="white", markeredgewidth=1.0, zorder=5)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(3e-3, 2e3)
    ax.set_ylim(8e-2, 8e3)
    ax.set_xlabel("频率 f（Hz）", fontsize=13)
    ax.set_ylabel("趋肤深度 δ（km）", fontsize=13)
    ax.grid(True, which="major", color=GREY_L, lw=0.9)
    ax.tick_params(labelsize=12)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(loc="upper right", fontsize=12.5, frameon=False, title="电阻率 ρ", title_fontsize=12.5)
    ax.text(0.04, 0.95, "δ（km）≈ 0.503 × √( ρ / f )", transform=ax.transAxes, fontsize=14, color=INK,
            va="top", fontweight="bold")
    ax.text(0.31, 0.80, "频率越低 → 穿透越深\n电阻率越高 → 穿透越深", transform=ax.transAxes, fontsize=12.5,
            color=GREY, va="top", linespacing=1.6)
    ax.text(0.04, 0.05, "线上的圆点就是上表里的数值", transform=ax.transAxes, fontsize=11.5, color=GREY, va="bottom")
    save(fig, "skin_depth")


if __name__ == "__main__":
    site_layout()
    fft_windows()
    remote_reference()
    curves_good_bad()
    skin_depth()
    print("figures written to", OUT_DIR)
