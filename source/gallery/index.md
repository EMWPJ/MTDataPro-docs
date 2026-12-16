{.unnumbered}
# 实例展示

把前面各章的操作串成四个常见场景。每个场景只列步骤和要确认的地方，具体操作点链接进入对应章节。

## 场景一：Phoenix 宽频数据处理

**适用数据**：MTU-5 / 5A，`.tbl` + `.ts` 文件

| 步骤 | 操作 | 确认 | 详见 |
|:---:|:---|:---|:---|
| 1 | 新建工程，建好工区与分组 | 工程树结构完整 | [第 3 章](../chapters/chapter3.md) |
| 2 | 分组右键 **Load Sites** 或 **Load Dir Phoenix Sites** | 测点数量与野外记录一致 | [第 4 章](../chapters/chapter4.md) |
| 3 | **Tools → Time Series Viewer** 看波形 | 五个通道齐全，没有长时间断记 | [第 8 章](../chapters/chapter8.md) |
| 4 | 分组右键 **FFT Process → All Sites** | **Threads** 页里的任务跑完 | [第 5 章](../chapters/chapter5.md) |
| 5 | 逐个测点 **Edit Spectrum**：看曲线、剔除坏频点、**设为结果**、**Save All** | 曲线形态合理 | [第 6 章](../chapters/chapter6.md) |
| 6 | 右键测点 → **Export EDI → Impedance** | EDI 能在反演软件里打开 | [第 7 章](../chapters/chapter7.md) |

## 场景二：远参考处理

**适用场景**：测区附近有同步观测的参考站，要压制本地噪声。

1. 把参考站和本地测点放进**同一个分组**（参考站用 **Load Sites (Append)** 追加导入），确认两站的采集时间有重叠。
2. 在**参考站**上右键 **Batch Remote Reference**，勾选本地测点，登记参考站。
3. 逐个打开本地测点的 **Edit Spectrum**，点**新建**，在“新建处理”窗口里勾选参考站，远参考方案默认选 RH。
4. 点**添加**得到新版本，右键它 → **设为结果**，**Save All** 后导出 EDI。

详见 [第 3 章 · 远参考站管理](../chapters/chapter3.md#远参考站管理) 和 [第 6 章 · 远参考估计](../chapters/chapter6.md#远参考估计)。

## 场景三：批量处理与导出

1. 分组右键 **FFT Process → All Sites** 批量计算；工区层级直接右键 **FFT Process**。
2. 逐个测点看曲线，把不打算交付的测点用 **Data Quality** 标成“不合格”。
3. 分组右键 **Export EDIs**，或工区右键 **Export EDI**，在确认框里选**是**，跳过“不合格”的测点。
4. 想批量检查曲线时，用 **Tools → Batch Plot** 批量出图，或按 [Python 绘图教程](../tutorial/plotting.md) 自己画。

## 场景四：清洗加权（追求最好的处理效果）

稳健估计方案选 **Thomson Pre-Weighted**（汤姆森加权）。

| 轮次 | 起点 | 操作 | 得到 |
|:---:|:---|:---|:---|
| 准备 | FFT 后的默认版本 | 在 Edit Spectrum 里剔除明显的坏频点，确认曲线走势合理 | 形态合理的曲线 |
| 第 1 轮 | 准备好的版本 | 新建 → 曲线预测（AI 重构阻抗）→ 弱清洗 → 添加 | 曲线形态更新 |
| 第 2 轮 | 第 1 轮的新版本 | 新建 → 曲线预测 → 中清洗 → 添加 | 曲线形态再更新 |
| 第 3 轮 | 第 2 轮的新版本 | 新建 → 曲线预测 → 强清洗 → 添加 | 最终版本 |

最后右键最终版本 → **设为结果**，**全部保存**，再导出 EDI。处理逻辑和详细步骤见 [第 6 章 · 清洗加权](../chapters/chapter6.md#清洗加权)。

## 处理结果示例

多测点对比：同一分组 4 个测点的视电阻率与相位曲线叠放在一张图里，便于检查相邻测点是否一致（操作见[第 7 章](../chapters/chapter7.md)）。

![多测点视电阻率与相位曲线对比](../_static/images/shots/ch7_08_compare.png)

地图视图：工程内全部测点按坐标显示，放大后查看测点分布，悬停可以查看曲线（操作见[第 8 章](../chapters/chapter8.md)）。

![地图视图（放大后）](../_static/images/shots/ch8_06_map_zoomed.jpg)
