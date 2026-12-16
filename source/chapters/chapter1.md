# 软件概述

```{admonition} 本章要点
:class: keypoints
- 主界面分两栏：左侧是**工程树**（工程 → 工区 → 分组 → 测点），右侧是**视图**（Map / Curve / Threads）。
- 日常操作主要用**工程树的右键菜单**；顶栏菜单负责工程管理、处理方案、工具和软件设置。
- 处理主线只有四步：导入测点 → **FFT Process** → **Edit Spectrum** → **Export EDI**。第一次处理请照 [快速入门](../intro/quickstart) 走一遍。
- 追求处理效果时，用第 6 章的**清洗加权**：先有合理的曲线，AI 重构阻抗，再弱、中、强三档清洗逐轮加权。
```

## 主窗口布局

![MTDataPro 主窗口（已打开工程并选中一个测点）](../_static/images/shots/ch1_01_main.png)

| 区域 | 说明 |
|:---|:---|
| **左侧 DataTab → Project** | 工程树：工程 → 工区 → 分组 → 测点；右键菜单是日常操作入口 |
| **右侧 ViewTab** | Map / Curve / Threads（默认可见）；Time Series、Calibration 选项卡在部分版本中隐藏，时序与标定请用 **Tools** 菜单的独立查看器 |
| **菜单栏** | Project、Project Setting、Tools、Synthesis、MTDP Setting、Help；**TS Process** / **Forward** 菜单按授权显示 |

在工程树中**单击**测点，右侧 **Curve** 视图即显示该点曲线；切换到 **Map** 选项卡时加载**工程内全部测点**位置。

## 数据层次结构

MTDataPro 用四级层次组织数据。下图说明每一级是什么，以及在它上面右键能做什么：

```mermaid
flowchart TB
    P["工程<br/><small>一个勘探项目<br/>右键：新建工区、加载工区包</small>"] --> W["工区<br/><small>同一区域的测点<br/>右键：新建分组、批量建分组、导出工区</small>"]
    W --> G["分组<br/><small>使用同一个远参考站的测点放在一组<br/>右键：导入测点、FFT Process、批量导出 EDI</small>"]
    G --> S["测点<br/><small>一个观测点的全部数据<br/>右键：Edit Spectrum（精细处理）、导出 EDI</small>"]
    class P start
    class G key
    class S result
```

工程、工区、分组的管理操作见 [第 3 章](chapter3)，工程文件与备份说明见 [附录 C](../appendices/appendixC)。

## 菜单结构

MTDataPro 的菜单分**顶栏主菜单**与**工程树右键菜单**，日常处理以右键菜单为主。

### 顶栏主菜单

![顶栏主菜单（自上而下：项目、工具、时间序列处理、MTDP设置、项目设置）](../_static/images/shots/ch1_02_menu_project.png)

![顶栏主菜单（自上而下：项目、工具、时间序列处理、MTDP设置、项目设置）](../_static/images/shots/ch1_03_menu_tools.png)

![顶栏主菜单（自上而下：项目、工具、时间序列处理、MTDP设置、项目设置）](../_static/images/shots/ch1_04_menu_ts.png)

![顶栏主菜单（自上而下：项目、工具、时间序列处理、MTDP设置、项目设置）](../_static/images/shots/ch1_05_menu_setting.png)

![顶栏主菜单（自上而下：项目、工具、时间序列处理、MTDP设置、项目设置）](../_static/images/shots/ch1_07_menu_projsetting.png)

| 菜单 | 常用项 | 用途 |
|:---|:---|:---|
| **Project** | New / Open / ReOpen / Save / Close Project、Restore AutoSave | 新建、打开、最近工程、保存、关闭工程（不退出软件）、自动备份恢复 |
| **Project Setting** | Process Schema、Phoenix FFT Setting | FFT 处理方案与 Phoenix 专用参数 |
| **Tools** | 批量成图 (Batch Plot)、多测点曲线对比、Time Series Viewer、Calibration Viewer | 批量出版图、曲线对比、独立时序/标定查看 |
| **Tools** | Split/Merge Phoenix TS、Fix TBL Coordinate 等 | Phoenix 数据维护（按需使用） |
| **Synthesis** | Synthetic | 点击跳转开源 [Synthetic-MT-Python](https://github.com/EMWPJ/Synthetic-MT-Python) |
| **TS Process / Forward** | MTU Downsample、Electric Dipole、MT2D Quadtree Forward 等 | 时序专项与正演功能，**按授权显示**（手册不展开） |
| **MTDP Setting** | Box/Sensor 标定目录、管理标定路径、最大线程、**坐标轴范围**、**地图图层设置**、语言/Language | 首次使用需要设置的选项见 [安装 · 首次使用建议](../intro/install.md#首次使用建议) |
| **Help** | 使用说明、关于 | **使用说明**在浏览器打开 [在线手册](https://emwpj.github.io/MTDataPro-docs/)；**关于**显示版本信息 |

首次使用请先完成 **MTDP Setting** 里的标定路径、线程数和界面语言设置，见 [安装 · 首次使用建议](../intro/install.md#首次使用建议)。

### 工程树右键菜单

![测点右键菜单：在工程树的测点上单击右键即可打开](../_static/images/shots/ch3_ctx_site.png)

右键菜单根据选中的对象（工程、工区、分组、测点）显示不同的操作，是导入、处理、导出的主要入口。全部菜单项见 [附录 A · 右键菜单速查](../appendices/appendixA.md#右键菜单速查)，各菜单的操作步骤在第 3～7 章讲解。

**使用建议：**

1. **批量操作在分组或工区层级做**：FFT、导出 EDI 等用分组/工区右键更高效；要跨分组任意组合，在工程树右键**显示勾选框**后勾选测点，再用**批量操作**菜单（见 [第 3 章](chapter3.md#勾选与批量操作)）。
2. **处理顺序**：Load Sites → FFT Process → Edit Spectrum → Export EDI。
3. **远参考**：先在参考站右键 **Batch Remote Reference** 批量预处理，再在 **Edit Spectrum** 中勾选远参考并选 Robust 方案。
4. **质量标记**：处理完成后设置 **Data Quality**，便于筛选导出。

## 常见工作流程

| 场景 | 做法 | 详见 |
|:---|:---|:---|
| 常规处理 | 导入测点 → FFT Process → Edit Spectrum 筛选与估计 → Export EDI | [快速入门](../intro/quickstart) |
| 追求最好的处理效果（RMSMR） | 做**清洗加权**：AI 重构阻抗 → 弱清洗 + 加权 → 更新曲线 → 重构 → 中清洗 + 加权 → 更新 → 重构 → 强清洗 + 加权 | [第 6 章 · 清洗加权](chapter6.md#清洗加权) |
| 远参考处理 | 参考站与本地测点放在同一个分组 → 参考站右键 **Batch Remote Reference** → 本地测点在“新建处理”窗口里勾选参考站、选远参考方案 | [第 3 章](chapter3)、[第 6 章](chapter6) |
| 批量处理 | 分组右键 **FFT Process → All Sites** → 逐站 Edit Spectrum → 分组右键 **Export EDIs** 或工区右键 **Export EDI** | [第 5 章](chapter5)、[第 7 章](chapter7) |
| 强干扰环境 | 先用自动筛选得到形态合理的曲线，再做清洗加权（RMSMR 流程） | [第 6 章](chapter6)、[第 2 章](chapter2) |

处理完成后，按下面的顺序检查结果。软件不设合格标准，是否采用由处理人员根据曲线的整体形态判断：

| 检查什么 | 期望的样子 | 不满意时 |
|:---|:---|:---|
| 视电阻率曲线 | 连续、平滑，没有孤立地偏离整体趋势的点 | 剔除异常频点，或做清洗加权 |
| 相位曲线 | 随频率平稳变化，没有成片的跳变 | 检查近场干扰，剔除异常频段 |
| 两个方向（X·Y 与 Y·X） | 两条曲线放在一起没有互相矛盾的跳变 | 剔除坏频点后重新估计 |
| 误差棒 | 没有大得离谱的频点 | 延长采集时间，或增加叠加次数 |

## 获取帮助

![Help 菜单：使用说明 / 关于](../_static/images/shots/ch1_10_menu_help.png)

- 菜单 **Help → 使用说明** 在浏览器中打开 [MTDataPro 在线手册](https://emwpj.github.io/MTDataPro-docs/)
- **Help → 关于** 查看软件版本

![“帮助 → 关于”对话框](../_static/images/shots/ch1_06_about.png)

- 遇到问题请先查 [常见问题 FAQ](../appendices/appendixD)，仍未解决请联系技术支持（见 [简介 · 联系方式](../intro/index)）
