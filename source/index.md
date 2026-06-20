# MTDataPro 中文手册

欢迎使用 **MTDataPro** 用户说明文档。本手册面向一线数据处理人员，讲解从数据导入到结果导出的完整操作流程，不涉及软件内部实现细节。

## 推荐阅读路径

```mermaid
graph TD
    A[简介与安装] --> B[快速入门]
    B --> C[工程管理]
    C --> D[仪器数据导入]
    D --> E[时间序列处理]
    E --> F[筛选与估计]
    F --> G[导出与可视化]
    
    style A fill:#EBF5FB
    style B fill:#D5F5E3
    style G fill:#FDEBD0
```

| 阶段 | 章节 | 内容 |
|:---:|:---|:---|
| 入门 | [简介](intro/index) · [安装](intro/install) · [快速入门](intro/quickstart) | 软件概述、授权、10 分钟上手 |
| 原理 | [第 2 章](chapters/chapter2) | MT 方法基础（可选阅读） |
| 实操 | [第 3 章](chapters/chapter3) · [第 4 章](chapters/chapter4) · [第 5 章](chapters/chapter5) | 工程管理、数据导入、FFT 处理 |
| 进阶 | [第 6 章](chapters/chapter6) · [第 7 章](chapters/chapter7) · [第 8 章](chapters/chapter8) | 筛选估计、导出、视图功能 |
| 参考 | [附录 A/B/D](appendices/appendixA) · [实例展示](gallery/index) · [Python 绘图教程](tutorial/plotting) | 快捷键、参数表、FAQ |

> 本手册**不包含**正演建模、合成时间序列、SSA/MSSA、New Spectrum Editor 等尚未完善或研发向功能的说明。

```{toctree}
:hidden:
:caption: 1 软件简介
:maxdepth: 2

intro/index
intro/install
intro/quickstart
```

```{toctree}
:hidden:
:caption: 2 MT原理
:maxdepth: 2

chapters/chapter2
```

```{toctree}
:hidden:
:caption: 3 数据处理
:maxdepth: 2

chapters/chapter3
chapters/chapter4
chapters/chapter5
chapters/chapter6
chapters/chapter7
chapters/chapter8
```

```{toctree}
:hidden:
:caption: 4 附录与教程

gallery/index
tutorial/plotting
appendices/appendixA
appendices/appendixB
appendices/appendixD
```

---

&copy; 版权所有 2026, 王培杰。最后更新于 {sub-ref}`today`。

利用 [Sphinx](https://www.sphinx-doc.org/) 构建，使用的 [sphinx_rtd_theme 主题](https://github.com/readthedocs/sphinx_rtd_theme) 由 [Read the Docs](https://readthedocs.org) 开发。
