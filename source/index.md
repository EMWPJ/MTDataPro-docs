# MTDataPro 中文手册

<!-- {.unnumbered}: PDF 里本节不参与章编号(正文里的“第 1 章…第 8 章”指 chapters/chapter1~8) -->

{.unnumbered}
## 推荐阅读路径

当前版本 **{sub-ref}`release`** · [下载 PDF 手册](https://emwpj.github.io/MTDataPro-docs/mtdatapro.pdf) · [查看更新日志](appendices/appendixE)

欢迎使用 **MTDataPro** 用户说明文档。本手册面向一线数据处理人员，讲解从数据导入到结果导出的完整操作流程，不涉及软件内部实现细节。

第一次使用，请从 [快速入门](intro/quickstart) 开始，约 10 分钟即可完成第一次处理；之后按下表的主线查阅各章。

### 主线：从原始数据到 EDI

<!-- 流程图排在文字之间, 不要紧贴页首: 图较高, PDF 里独占一页 -->

```mermaid
flowchart LR
    A["建工程<br/><small>工程 → 工区 → 分组</small>"] --> B["导入数据<br/><small>原始时间序列</small>"]
    B --> C["FFT 处理<br/><small>频谱文件 FC</small>"]
    C --> D["精细处理<br/><small>处理版本</small>"]
    D --> E["导出结果<br/><small>EDI、图件</small>"]
    class A start
    class D key
    class E result
```

| 步骤 | 章节 | 在这一步要做的事 |
|:---:|:---|:---|
| 准备 | [简介](intro/index) · [安装](intro/install) | 安装软件，完成首次使用设置（标定路径、线程数、界面语言） |
| 上手 | [快速入门](intro/quickstart) · [第 1 章](chapters/chapter1) | 10 分钟走通一次完整处理；认识界面、菜单和常用工作场景 |
| 建工程 | [第 3 章](chapters/chapter3) | 建立 工程 → 工区 → 分组 → 测点，设置坐标，管理远参考站 |
| 导入数据 | [第 4 章](chapters/chapter4) | 按仪器格式导入测点，确认标定文件 |
| FFT | [第 5 章](chapters/chapter5) | 执行 FFT；处理方案会自动带出，要改频段或频点时才需要配置 |
| 筛选与估计 | [第 6 章](chapters/chapter6) | 在 Edit Spectrum 中筛选频点、估计阻抗；做**清洗加权**（效果最好） |
| 导出与出图 | [第 7 章](chapters/chapter7) | 导出 EDI，批量成图，导出地理信息 |
| 查看数据 | [第 8 章](chapters/chapter8) | 地图、曲线、时间序列、标定曲线、线程进度 |

### 按任务查找

| 我要…… | 看这里 |
|:---|:---|
| 追加导入测点，不覆盖已有测点 | [第 4 章 · 导入方式总览](chapters/chapter4.md#导入方式总览) |
| 批量导入一个目录下的多个 Phoenix 测点 | [第 4 章 · Phoenix MTU-5/5A](chapters/chapter4.md) |
| 调整频段、批量添加频点 | [第 5 章 · 调整频段与频点](chapters/chapter5.md#调整频段与频点) |
| 找不到标定文件，或曲线幅值不对 | [安装 · 首次使用建议](intro/install.md#首次使用建议)、[第 5 章 · 标定与系统响应](chapters/chapter5.md#标定与系统响应) |
| 用远参考压制噪声 | [第 3 章 · 远参考站管理](chapters/chapter3.md#远参考站管理)、[第 6 章](chapters/chapter6.md) |
| 处理强干扰数据，或追求最好的处理效果 | [第 6 章 · 清洗加权（RMSMR）](chapters/chapter6.md#清洗加权)：AI 重构阻抗后，弱、中、强三档清洗逐轮加权 |
| 判断曲线能不能用 | [第 6 章 · 看哪条曲线](chapters/chapter6.md#看哪条曲线)、[第 2 章 · 数据质量评估](chapters/chapter2.md#第五步数据质量评估) |
| 批量导出 EDI、批量出图 | [第 7 章](chapters/chapter7.md) |
| 工程备份与恢复 | [第 3 章 · 工程文件管理](chapters/chapter3.md#工程文件管理) |
| 查某个右键菜单是做什么的 | [附录 A · 菜单速查](appendices/appendixA.md#右键菜单速查) |
| 调参数（进阶） | [附录 B · 调参参考](appendices/appendixB.md) |
| 遇到问题 | [附录 D · 常见问题](appendices/appendixD.md) |
| 查一个术语是什么意思 | [附录 G · 术语表](appendices/appendixG.md) |
| 用 Python 自己画图 | [Python 绘图教程](tutorial/plotting) |

### 选读与参考

- [第 2 章 MT 原理](chapters/chapter2)：可选阅读，需要理解视电阻率、远参考、Robust 估计等概念时查阅。
- [实例展示](gallery/index)：三个常见场景的完整步骤与处理结果。
- [附录 C 文件格式](appendices/appendixC)、[附录 E 更新日志](appendices/appendixE)、[附录 F 图表操作](appendices/appendixF)、[附录 G 术语表](appendices/appendixG)。

> 本手册**不包含**以下模块：正演建模（1D / 3D）、CAM 通道处理、地震 / 断层目录等研发或专项功能。这些模块仅在相应授权版本中提供，请联系开发团队获取专题资料。合成时间序列已迁移至开源版（软件菜单 **Synthesis** 点击跳转 [Synthetic-MT-Python](https://github.com/EMWPJ/Synthetic-MT-Python)）。

<!-- toctree 的位置不影响网页导航; PDF 构建时由 conf.py 的 setup() 处理它所在的层级 -->

```{toctree}
:hidden:
:caption: 1 入门
:maxdepth: 2

intro/index
intro/install
intro/quickstart
chapters/chapter1
```

```{toctree}
:hidden:
:caption: 2 MT 原理（选读）
:maxdepth: 2

chapters/chapter2
```

```{toctree}
:hidden:
:caption: 3 数据处理（主线）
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
:caption: 4 实例、教程与附录

gallery/index
tutorial/plotting
appendices/appendixA
appendices/appendixB
appendices/appendixC
appendices/appendixD
appendices/appendixE
appendices/appendixF
appendices/appendixG
appendix/contributing
```
