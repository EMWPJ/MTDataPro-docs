{.unnumbered}
# 快速入门

本教程带你在 10 分钟左右完成第一次 MT 数据处理：从原始数据走到一版可以导出的视电阻率和相位曲线。

## 处理流程概览

```mermaid
flowchart LR
    A["① 创建工程"] --> B["② 导入测点数据"]
    B --> C["③ 执行 FFT"]
    C --> D["④ 精细处理"]
    D --> E["⑤ 导出结果"]
    class A start
    class D key
    class E result
```

| 步骤 | 操作入口 | 做什么 |
|:---:|:---|:---|
| 1 | **Project → New Project** | 创建工程 |
| 2 | 分组右键 → **Load Sites** | 导入仪器数据 |
| 3 | 分组右键 → **FFT Process** | 生成频谱文件（FC） |
| 4 | 测点右键 → **Edit Spectrum** | 看曲线、剔除坏频点、估计阻抗 |
| 5 | 测点右键 → **Export EDI** | 导出结果 |

```{admonition} 界面语言
:class: tip
本手册的截图都是**中文界面**；正文里菜单名写英文，并在第一次出现时附上中文。两种语言下菜单位置完全相同。常用菜单的对照（可在 **MTDP Setting → Language** 里切换，立即生效）：

| 英文界面 | 中文界面 |
|:---|:---|
| Project / Project Setting / MTDP Setting / Tools | 项目 / 项目设置 / MTDP设置 / 工具 |
| New Project / Open Project / Save Project / Close Project | 新建项目 / 打开项目 / 保存项目 / 关闭项目 |
| New WorkArea / New Group | 新建工区 / 新建分组 |
| Load Sites / Load Sites (Append) | 加载测点 / 加载测点 (追加) |
| Process Schema | 处理方案 |
| FFT Process | FFT 处理 |
| Edit Spectrum | 精细处理 |
| Batch Remote Reference | 远参考站批量处理 |
| Export EDI → Impedance / Spectrum / MTpy Format / PLT | 导出 EDI → 阻抗 / 频谱 / MTpy 格式 / PLT |
| Data Quality → Perfect / Good / Fair / Pass / Fail | 数据质量 → 完美 / 良好 / 一般 / 合格 / 不合格 |
| Sort Sites / Edit Site Table | 测点排序 / 编辑测点表格 |
| Time Series Viewer / Calibration Viewer | 时间序列查看器 / 标定查看器 |
| ViewTab 下的 Map / Curve / Time Series / Threads | 地图 / 曲线 / 时间序列 / 线程 |
| Edit Spectrum 窗口里的 Save All / Delete Freq / Choose All | 全部保存 / 删除频点 / 所有频点全选 |

完整的菜单对照见[附录 A](../appendices/appendixA.md)。
```

---

## 步骤 1：创建工程

![新建工程：先选择存放工程的目录](../_static/images/shots/ch3_01_new_project.png)

1. 启动 MTDataPro。
2. 选择 **Project → New Project**。
3. 填写工程名称，指定工程目录和数据目录，点确认。

你会看到：左侧的工程树里出现一个新工程，下面带有**工区**和**分组**两个层级，再往下就是测点：

```mermaid
flowchart TB
    P["工程"] --> W["工区"]
    W --> G1["分组 1"]
    W --> G2["分组 2"]
    G1 --> S1["测点 1"]
    G1 --> S2["测点 2"]
    G1 --> S3["测点 ……"]
    class P start
```

---

## 步骤 2：导入测点数据

![分组右键 → 加载测点（Load Sites）：在文件对话框中选择仪器数据文件](../_static/images/shots/ch4_01_load_sites.png)

1. 在工程树里右键**分组** → **Load Sites**。
2. 在文件对话框里选择测点数据文件：Phoenix 选 `.tbl`，Metronix 选 `.mxsite`，LEMI 选 `.lemi`。
3. 软件按文件自动识别仪器类型，不用选品牌。

你会看到：测点出现在工程树里，工程目录下为每个测点建好了数据文件夹。

```{admonition} 注意：覆盖还是追加
:class: warning
**Load Sites** 会**先清空分组里已有的测点**。要补导入测点，或者追加远参考站，用 **Load Sites (Append)**。各格式的导入方法见[第 4 章](../chapters/chapter4.md)。
```

---

## 步骤 3：执行 FFT

![分组右键 → FFT 处理：选择要处理的测点范围](../_static/images/shots/ch5_04_fft_menu.png)

1. 右键**分组** → **FFT Process** → **All Sites**。
2. 弹出处理方案对话框（**Process Schema**），里面已经带出了一套方案。核对后直接点**确定**。
3. FFT 在后台运行，进度在 **ViewTab → Threads** 里看。

你会看到：**Threads** 页里出现 FFT 任务。算完后，测点右键菜单里的 **Edit Spectrum** 就可以用了。

处理方案一般不用配置：软件会自动带出最近用过的方案。要改频段或频点时才需要进这个对话框，见[第 5 章](../chapters/chapter5.md)。

导入后想先看一眼原始波形：**Tools → Time Series Viewer**。

![时间序列查看器中显示的 5 通道原始波形](../_static/images/shots/ch8_03_ts_viewer.png)

---

## 步骤 4：精细处理

![精细处理（Edit Spectrum）窗口](../_static/images/shots/ch6_01_main.jpg)

1. 右键测点 → **Edit Spectrum**。
2. 在曲线区的**视电阻率相位**页看曲线：上幅图是视电阻率，下幅图是相位；红色是 X·Y 方向，蓝色是 Y·X 方向。
3. **左键点选**一个明显偏离整体趋势的频点（图上出现一条黄色竖线），点工具条上的 **Delete Freq**。这个频点整条被剔除。对每个坏频点重复这一步。
4. 在左侧的 **Edit List** 里**右键要采用的版本 → 设为结果（Set As Result）**。
5. 点 **Save All**。

你会看到：曲线在剔除的频点处断开。

剔多了想恢复，点 **Choose All**（所有频点全选），它的意思是“恢复被剔除的数据”。

```{admonition} 想要更好的效果
:class: tip
只是剔几个坏频点，是最快的做法。追求处理效果时，用**清洗加权**：AI 重构阻抗后，弱、中、强三档清洗逐轮加权，见[第 6 章 · 清洗加权](../chapters/chapter6.md#清洗加权)。有远参考站时，先把参考站和本地测点放进同一个分组，见[第 3 章 · 远参考站管理](../chapters/chapter3.md#远参考站管理)。
```

---

## 步骤 5：导出结果

![测点右键 → 导出 EDI；下方为批量成图得到的测点图件](../_static/images/shots/ch7_05_edi_menu.png)

1. 确认已经在 Edit Spectrum 里**设为结果**并点了 **Save All**。
2. 右键**测点** → **Export EDI → Impedance**，选择保存位置。批量导出时右键**分组** → **Export EDIs → Impedance**，选择输出目录。
3. 批量导出时会弹出确认框：选**是**导出除“不合格”以外的测点，选**否**只导出标记为“不合格”的测点。

你会看到：输出目录里每个测点一个 `.edi` 文件。

![测点右键 → 导出 EDI；下方为批量成图得到的测点图件](../_static/images/shots/ch7_03_batchplot_result.png)

**可选**：在测点右键 **Data Quality** 里标记质量等级（这是给人看的标记，由你自己的判断决定）；分组右键 **Export Data Quality** 可以导出等级汇总。

---

## 下一步

- [第 3 章 数据工程管理](../chapters/chapter3.md)：工区、分组、测点，远参考站，备份与恢复。
- [第 5 章 时间序列处理](../chapters/chapter5.md)：处理方案，频段与频点。
- [第 6 章 数据筛选与估计](../chapters/chapter6.md)：清洗加权、远参考估计、自动筛选。
- [第 7 章 结果输出与可视化](../chapters/chapter7.md)：EDI 导出、批量成图。
- [第 8 章 视图功能](../chapters/chapter8.md)：地图、时间序列、曲线视图。
