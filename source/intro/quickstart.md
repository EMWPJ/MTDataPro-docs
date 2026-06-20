# 快速入门

本教程引导您在约 10 分钟内完成第一次 MT 数据处理。以下步骤均对照 MTDataPro 实际菜单与右键操作编写。

## 处理流程概览

```mermaid
graph LR
    A[创建工程] --> B[导入测点]
    B --> C[配置处理方案]
    C --> D[FFT 处理]
    D --> E[频谱筛选]
    E --> F[导出 EDI]
```

![典型用户处理流程](../_static/images/user_workflow.png)

| 步骤 | 操作入口 | 说明 |
|:---:|:---|:---|
| 1 | **Project → New Project** | 创建 `.MTDPE` 工程文件 |
| 2 | **测段右键 → Load Sites** | 从数据目录批量导入仪器测点 |
| 3 | **Project Setting → Process Schema** | 配置 FFT 频段与处理参数 |
| 4 | **测点/测段右键 → FFT Process** | 执行频谱计算 |
| 5 | **测点右键 → Edit Spectrum** | 筛选数据、估计阻抗 |
| 6 | **工区右键 → Export EDI** | 导出反演用结果文件 |

> **界面语言**：菜单可能显示英文（如 `Load Sites`、`FFT Process`），与上表中文含义一致。可在 **MTDP Setting → Language → Chinese** 切换界面语言。

---

## 步骤 1：创建工程

1. 启动 MTDataPro（双击 `MTDPxxxx.exe` 或 `MTDPxxxxV.exe`）
2. 选择 **Project → New Project**
3. 填写工程名称，指定工程目录与数据目录
4. 点击确认创建

新建工程后，左侧工程树会出现四级结构：**工程 → 工区 → 测段 → 测点**。

```mermaid
graph TD
    P[工程 Project] --> W[工区 WorkArea]
    W --> G[测段 Group]
    G --> S[测点 Site]
```

---

## 步骤 2：导入测点数据

1. 在工程树中展开目标**工区**，选中**测段**（若无测段，右键工区 → **New Group**）
2. 右键测段，选择 **Load Sites**
3. 在文件对话框中选择测点数据文件（如 Phoenix 的 `.tbl`、Metronix 的 `.mxsite`、LEMI 的 `.lemi` 等）
4. 确认覆盖提示后，测点将出现在工程树中

> **Load Sites 会清空测段内已有测点**。追加远参考站或补导入时，请用 **Load Sites (Append)**。详见 [第 4 章 · 覆盖 vs 追加](../chapters/chapter4.md)。

各仪器对应的数据格式详见 [第 4 章：仪器数据导入](../chapters/chapter4.md)。

---

## 步骤 3：配置处理方案

FFT 处理前需配置处理方案（Process Schema）：

1. 选择 **Project Setting → Process Schema**
2. 在对话框中设置各频段的采样率、FFT 窗口长度、重叠率、窗函数等参数
3. 保存方案并确认

> 若未配置处理方案就执行 FFT，软件会提示 *Process Schema Not Set*，按提示打开配置窗口即可。

---

## 步骤 4：查看时间序列（可选）

导入后建议先检查原始数据质量，使用 **Tools → Time Series Viewer**：

1. **Tools → Time Series Viewer**
2. 打开测点数据文件（如 `.tbl`）
3. 在查看器内勾选通道，检查波形是否正常

> **Curve** 视图：在工程树中**单击**测点，切换到 **ViewTab → Curve** 可查看已处理曲线（需先完成 FFT）。

---

## 步骤 5：执行 FFT 处理

1. 在工程树中选中要处理的**测点**或**测段**
2. 右键选择 **FFT Process**
3. 处理在后台线程中运行，可在 **ViewTab → Threads** 查看进度
4. 完成后测点状态更新，可进入 **Edit Spectrum**

**批量处理**：
- **测段**：**FFT Process → All Sites**（全部重算）或 **Left / 剩余测点**（仅尚无 FC 的测点）
- **工区/工程**：右键 **FFT Process** 直接处理下属全部测点（无 All Sites 子菜单）

---

## 步骤 6：频谱筛选与阻抗估计

1. （可选）若使用远参考：参考站右键 → **Set as Group Remote Site**（批量预处理，须在打开编辑器前完成）
2. 右键测点 → **Edit Spectrum**
3. 在编辑器中：
   - **RhoPhs** 页查看视电阻率/相位曲线
   - **Coherence** 页检查相干度（建议 > 0.7）
   - 点选坏频点后点击 **Delete Freq** 剔除
   - 左侧面板配置 **Robust Schema** 与远参考（勾选 **Available Remote Sites**）
4. 点击底部 **Save All** 保存全部编辑版本

详细筛选与 MD/GA 自动筛选见 [第 6 章](../chapters/chapter6.md)。

---

## 步骤 7：导出结果

1. 确认各测点已完成 FFT、已在 Edit Spectrum 中 **Save All**
2. 右键**测点** → **Export EDI → Impedance**；或右键**测段** → **Export EDIs → Impedance** 批量导出
3. 批量导出时选择输出目录；确认框选 **是** 导出正常质量测点（Data Quality 0–3），选 **否** 导出 Unqualified 测点
4. 也可右键**工区** → **Export EDI** 一次导出工区内全部测点（输出到同一目录，文件名为 `{测点名}.EDI`；若有重名测点请注意覆盖）
5. 检查生成的 `.edi` 文件

**可选**：在测点右键 **Data Quality** 标记质量等级，测段右键 **Export Data Quality** 导出汇总文件。

---

## 下一步

完成快速入门后，建议按以下顺序深入学习：

1. [第 3 章：数据工程管理](../chapters/chapter3.md) — 工程结构与批量操作
2. [第 5 章：时间序列处理](../chapters/chapter5.md) — FFT 参数与频段配置
3. [第 6 章：数据筛选与估计](../chapters/chapter6.md) — Robust 估计与参考道
4. [第 7 章：结果输出与可视化](../chapters/chapter7.md) — 曲线查看与批量导出
5. [第 8 章：视图功能](../chapters/chapter8.md) — 地图、时序、曲线视图
