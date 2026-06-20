# 数据筛选与估计

本章介绍测点完成 FFT 后的**频谱筛选**与**阻抗估计**操作。

## 打开 Edit Spectrum

测点须先完成 FFT（存在傅里叶系数文件），否则 **Edit Spectrum** 菜单不可用。

**打开方式**：右键测点 → **Edit Spectrum**

```mermaid
graph LR
    A[FFT Process 完成] --> B[右键测点]
    B --> C[Edit Spectrum]
    C --> D[筛选频点]
    D --> E[Robust 估计]
    E --> F[查看 Rho/Phase 曲线]
    F --> G[Export EDI]
```

![Edit Spectrum 操作流程](../_static/images/spectrum_editor.png)

---

## 界面概览

```mermaid
graph TB
    subgraph 左侧
        L1[Edit List 编辑版本列表]
        L2[远参考站 Available Remote Sites]
        L3[Robust Schema / RR Schema]
    end
    subgraph 中部
        T[工具栏 Save / Delete Freq / MD / GA]
        C[RhoPhs / Tipper / Coherence 等曲线]
    end
    subgraph 底部
        B1[Save All 保存全部]
        B2[Exit 退出]
    end
    L1 --> C
    T --> C
```

| 区域 | 说明 |
|:---|:---|
| **Edit List** | 管理多个编辑版本：**New** 新建、**Copy** 复制当前方案（便于对比不同 Robust/远参考设置）、**Delete** 删除；下方列表切换版本 |
| **工具栏** | 保存、全选、剔除频点、马氏距离/遗传算法筛选 |
| **Advanced...** | 显示设置、自动筛选、双参数编辑、传递调度 |
| **曲线区** | 视电阻率/相位、相干度、倾子等子页 |
| **远参考区** | 勾选参考站，配置 **RR Schema** / **Robust Schema** |
| **Save All / Exit** | 保存全部修改后关闭窗口 |

---

## 工具栏按钮

工具栏分两行：**第一行**为保存与手动筛选，**第二行**为自动筛选入口。

| 按钮 | 功能 |
|:---|:---|
| **Save** | 保存当前编辑版本 |
| **Select All** | 选中全部数据点 |
| **Freq Select All** | 选中当前频率的全部数据 |
| **Delete Freq** | 剔除已选中的频点 |
| **Advanced...** | 打开高级功能子菜单（见下表） |
| **MD: Mahalanobis Distance** | 打开马氏距离筛选对话框 |
| **GA: Genetic Algorithm** | 打开遗传算法筛选对话框 |

**Advanced... 子菜单：**

| 菜单项 | 功能 |
|:---|:---|
| **Display Settings** | 误差棒（ErrorBar）、时轴（Time Axis）等显示选项 |
| **Auto Select** | 按相干度/传递函数等规则迭代筛选（与 GA 不同，见下文） |
| **2-Parameter Editor** | 双参数散点图筛选（如相干度-残差） |
| **Transmit Schedule** | 传递函数剔除规则管理 |

```mermaid
flowchart LR
    subgraph 手动
        A[Delete Freq] --> B[RhoPhs 复核]
    end
    subgraph 半自动
        C[Advanced → Auto Select] --> B
        D[MD: Mahalanobis Distance] --> B
    end
    subgraph 全自动
        E[GA: Genetic Algorithm] --> B
    end
    B --> F[Save All]
```

---

## 曲线查看

在 **Edit** 主选项卡中，通过左侧参数列表勾选要显示的曲线，右侧切换子页查看：

| 子页 | 日常用途 |
|:---|:---|
| **RhoPhs** | 视电阻率/相位——**最常用的质检页** |
| **Coherence** | 相干度，判断数据可信度 |
| **Tipper** | 倾子向量 |
| **Phase Tensor** | 相位张量（维性分析） |
| **CCZ** | 一致性约束阻抗 |
| **Spectrum** | 功率谱 |

**RhoPhs 页常用操作：**

- 左键点选或框选异常频点
- 点击 **Delete Freq** 剔除
- 在曲线区域右键可恢复已剔除频点
- **Display Settings** 中勾选 ErrorBar 显示误差棒

---

## 手动筛选

1. 切换到 **RhoPhs** 子页，查看 ρxy/ρyx、φxy/φyx 曲线
2. 点选或框选质量差的频点
3. 点击 **Delete Freq** 剔除
4. 在 **Coherence** 页确认相干度（建议 > 0.7 再用于反演）

---

## 自动筛选

Edit Spectrum 提供三种自动筛选方式，适用场景不同：

| 方式 | 入口 | 适用场景 |
|:---|:---|:---|
| **Auto Select** | **Advanced... → Auto Select** | 按相干度、传递函数等规则迭代剔除坏段 |
| **马氏距离 MD** | 工具栏 **MD: Mahalanobis Distance** | 单频或全频基于统计距离的异常剔除 |
| **遗传算法 GA** | 工具栏 **GA: Genetic Algorithm** | 强噪声、需全局优化保留频点组合 |

### Auto Select（Advanced 菜单）

适用于按物理指标（相干度、视电阻率误差等）逐轮剔除：

1. 工具栏 **Advanced... → Auto Select**
2. 设置 **Max % / Min %**（保留比例上下限）、**Exit Error %**（退出误差）、**Auto %**（每轮剔除比例）
3. 选择 **Schema**（如 **TransferFunction**、**Coherency**）与 **Sort Type**
4. 点击 **Execute** 执行迭代筛选
5. 返回 **RhoPhs** 查看曲线

### 马氏距离 MD

1. 点击 **MD: Mahalanobis Distance**
2. 设置 **Threshold**（阈值）与 **Iterations**（迭代次数）
3. 按需选择执行范围：

| 按钮 | 含义 |
|:---|:---|
| **Freq SA Select** | 当前频率，标准算法 |
| **Freq FixH Select** | 当前频率，固定 H 分量 |
| **All SA Select** | 全部频率 |
| **All FixH Select** | 全部频率，固定 H 分量 |

4. 需要调整参与 MD 的参数时，点击 **MD Parameter...**

### 遗传算法 GA

1. 点击 **GA: Genetic Algorithm**
2. 在 **Screening Type** 下拉框选择算法：

| 算法 | 说明 |
|:---|:---|
| Rhoplus SA | 基于 Rhoplus 参考角的角度筛选 |
| Rhoplus GA | 单频 Rhoplus 遗传算法 |
| Rhoplus MOGA | 多目标 Rhoplus MOGA（**日常推荐**） |
| Full Z MOGA | 全阻抗张量 MOGA |
| Full Z MOGA 1 | Full Z MOGA 变体 |
| Rhoplus MOGA 1 | Rhoplus MOGA 变体 |
| Rhoplus MOGA V2 | V2 版 Rhoplus MOGA |
| Full Z MOGA V2 | V2 版 Full Z MOGA |

3. 设置 **Concurrent**（并行线程数）与 **Reference Impedance**（Zxx/Zxy/Zyx/Zyy 勾选）
4. 点击 **Start Screening** 启动（运行中按钮显示进度，再次点击可停止）
5. 筛选完成后在 **RhoPhs** 页人工复核

> **注意**：同一时间只能运行一种 GA 筛选；若已有任务在跑，需等待完成后再启动新的。

---

## Robust 估计与远参考

### 远参考设置

1. 参考站与本地站在同一测段（**Load Sites (Append)** 导入参考站）
2. 参考站先完成 **FFT Process**（须已有 FC），再右键 → **Set as Group Remote Site**（批量预处理测段内其余测点）
3. 打开本地站 **Edit Spectrum**
4. 在 **Available Remote Sites** 列表勾选参考站
5. 选择 **RR Schema**（推荐 REH）并配置 **Robust Schema**
6. 点击 **Add** 生成估计结果，在 RhoPhs 页查看效果

### Robust 方法选择

在编辑器左侧面板的 **Robust Schema** 区域选择估计方法：

| 方法 | 适用场景 |
|:---|:---|
| 最小二乘 (LS) | 高质量、低噪声数据 |
| Regression-M (ME) | **日常推荐** |
| Repeated Median (RM) | 强干扰环境 |
| Bounded Influence (BI) | 含明显异常点 |

---

## 保存与导出

1. 确认曲线质量满意
2. 点击底部 **Save All** 保存全部编辑版本
3. 关闭编辑器，右键测点 → **Export EDI → Impedance**

> EDI 各格式说明见第七章。勿使用菜单中的 **New Spectrum Editor**（功能未完成）。

---

## 通道旋转恢复

传感器安装方向与地理北不一致时，可在工程树中校正：

1. 右键测点 → **Rotate Restore**（测点须已有 FC）
2. 设置 Ex/Ey/Hx/Hy 各通道旋转角度（度，逆时针为正）
3. 确认后更新 `.STFC` 并重新生成 Normal Edit

> 此操作会修改 FC 数据，建议处理前备份工程。

---

## 推荐处理流程

### 快速质检（约 2 分钟）

```
Edit Spectrum → RhoPhs 查看曲线 → Coherence 检查
→ 相干度 > 0.7 且曲线光滑 → Save All → Export EDI
```

### 标准处理（有远参考）

```
Set as Group Remote Site → Edit Spectrum 勾选参考站
→ RR Schema + Robust 估计 → 手动 Delete Freq 剔除坏点
→ Save All → Export EDI
```

### 强干扰环境

```
MD 预筛选（All SA Select）→ GA（Rhoplus MOGA）→ 人工 Delete Freq 复核
→ Save All → Export EDI
```

### 跳过 FFT（已有 FC）

若外部已提供傅里叶系数（`.STFC`），可跳过 FFT 直接进入编辑：

```
测点右键 Load FC → 选择 .STFC 文件 → Edit Spectrum 筛选/估计 → Save All → Export EDI
```

- 导入后 FC 保存为测点目录下的 `{测点名}.STFC`，**会覆盖**该测点已有 FC
- 程序按工程 **Process Schema** 首条方案的默认参数自动生成 **Normal Edit**（`.STFCG`），可直接打开 **Edit Spectrum** 继续编辑

---

## 常见问题

| 现象 | 处理建议 |
|:---|:---|
| Edit Spectrum 无法打开 | 测点须已有 FC：先 **FFT Process** 或 **Load FC** |
| 曲线脱节、跳变 | **Delete Freq** 或 Auto Select 剔除坏频点 |
| 远参考无改善 | 确认参考站已设为 **Set as Group Remote Site**，时间重叠 |
| 相位异常（<0° 或 >90°） | 检查近场效应，尝试远参考或剔除低频段 |
| 导出 EDI 为空 | 确认已 **Save All** 且选择了有效编辑版本 |
