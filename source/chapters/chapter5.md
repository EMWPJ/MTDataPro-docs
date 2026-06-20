# 时间序列处理

本章介绍时间序列数据的处理方法，包括FFT参数设置、频段管理、标定应用和滤波处理。

---

## FFT 与 Process Schema

**Process Schema**（处理方案）定义各频段的 FFT 长度、频率列表与估计参数。日常流程：

1. **Project Setting → Process Schema** 配置方案
2. 右键测点/测段 → **FFT Process** 执行计算

```mermaid
graph TD
    A[Process Schema 处理方案] --> B[频段 TS2/TS3/TS4/TS5]
    B --> C[子方案：FFT 窗长等]
    C --> D[频率点列表]
    D --> E[FFT Process 生成 FC]
```

| 操作 | 说明 |
|:---|:---|
| 打开方案 | **Project Setting → Process Schema** |
| 执行 FFT | 测点/测段/工区右键 **FFT Process** |
| 查看进度 | **ViewTab → Threads** |
| 后续处理 | 测点右键 **Edit Spectrum** |

Phoenix 宽频数据通常对应 TS2（24 kHz）～ TS5（15 Hz）四个频段，在方案树中分别配置。

### Phoenix 专用 FFT 参数

除 Process Schema 外，Phoenix 仪器还可单独配置 FFT 相关选项：

1. **Project Setting → Phoenix FFT Setting**
2. 按 Phoenix 多频段（TS2～TS5）调整与仪器采集对应的 FFT 参数
3. 与 Process Schema 配合使用；一般用户保持默认即可，遇到 Phoenix 频段不匹配时再修改

---

在 Process Schema 对话框中：

- **左侧树**：管理频段（如 TS2、TS3）及其子方案
- **右侧列表**：当前选中项的频率点
- **上部参数区**：FFT 窗长、叠加、估计方法等

常用操作：在频率列表区域**右键 → 批量添加**，可一次添加对数间隔频率点。

### 常用参数建议

| 参数 | 说明 | 典型设置 |
|:---|:---|:---|
| FFT 窗长（Sample Length） | 影响频率分辨率与耗时 | TS2 常用 65536，TS3 常用 8192 |
| 重叠率（Overlap） | 窗口重叠比例 | 50% 最常用 |
| 频率列表 | 输出频点 | 右键 **批量添加** 按倍频程生成 |

预设方案文件位于工程目录 `Configurations\`（如 `MT2Octave.XMLTSPS`），可在 Process Schema 对话框中打开复用。

---

## 频率管理

在 Process Schema 对话框中，选中子方案后可在右侧频率列表操作：

| 操作 | 说明 |
|:---|:---|
| 添加频率 | 手动输入单个频点 |
| **批量添加** | 对数/线性等间隔生成多个频点（MT 常用对数等比） |
| 删除 / 排序 | 删除选中频点，或升序/降序排列 |

Phoenix 四频段方案可使用「Phoenix 多频段」模式，自动将频点分配到 TS2～TS5。

---

## 全局 FFT 参数（简要）

在 Process Schema 各子方案中可设置窗函数、重叠率等。日常建议：

| 场景 | 窗函数 | 重叠率 |
|:---|:---|:---|
| Phoenix 中高频（TS2/TS3） | 汉宁窗 | 50% |
| Phoenix 低频（TS4/TS5） | 汉宁窗或布莱克曼窗 | 50%～75% |

详细参数保持默认即可；有特殊需求时再在对话框中逐项调整。

---

## 估计方法与筛选（简要）

在 Process Schema 或 Edit Spectrum 中可设置：

| 设置项 | 日常建议 |
|:---|:---|
| **参考道** | 有远参考站时选 Remote H（RH）或 Remote E/H（REH） |
| **稳健估计** | 一般数据用 Regression-M；强噪声用 Repeated Median |
| **自动筛选** | 可在 Process Schema 中启用 TransferFunction 或 Coherency 预筛 |

相干度在 **Edit Spectrum → Coherence** 页查看；马氏距离（MD）、遗传算法（GA）在编辑器工具栏使用。详细步骤见**第六章**。

### 保存处理方案

在 Process Schema 对话框中可将当前参数保存为 `.XMLTSPS` 文件，下次通过「打开」加载复用。

### 测段间复制处理方案（快捷键）

若多个测段需使用相同 FFT 参数，可在工程树中**选中测点**后：

| 快捷键 | 功能 |
|:---|:---|
| **Ctrl+Shift+D** | 复制**当前测点所在测段**的处理方案到缓冲区 |
| **Ctrl+D** | 将缓冲区方案粘贴到**当前测点所在测段**（跨测段时弹出确认） |

> 须在测点节点上操作；同一测段内粘贴会被忽略。测段未单独配置方案时，复制的是工程默认 **Process Schema**。

---

## 标定与系统响应

### 标定文件

```mermaid
graph LR
    A[CLB 电场盒标定]
    B[CLC 磁传感器标定]
    C[原始信号] --> D[应用标定] --> E[校正后信号]
    
    style A fill:#e8f5e9
    style B fill:#e3f2fd
    style E fill:#c8e6c9
```

| 类型 | 用途 |
|-----|------|
| CLB | 电场盒标定 |
| CLC | 磁传感器标定 |

### 应用标定

1. 导入数据后，在测段设置中配置标定文件
2. 系统自动匹配标定
3. FFT处理后自动应用标定

> 💡 **提示**：确保标定文件与仪器序列号匹配。

### 测段互标定（Group Inter Calibration）

当同一测段内已有**参考测点**与**待标定测点**，且两者均完成 FFT 与阻抗估计时，可根据阻抗曲线反推磁棒标定：

```mermaid
flowchart LR
    A[参考站 + 待标定站<br/>均有阻抗曲线] --> B[测段右键<br/>Group Inter Calibration]
    B --> C[选择 Reference Site / Site]
    C --> D[Cal Sensor Cal]
    D --> E[Save Sensor Cal<br/>生成 .CAL 文件]
    
    style A fill:#e3f2fd
    style E fill:#c8e6c9
```

**操作步骤：**

1. 右键**测段** → **Group Inter Calibration**
2. 在 **Sensors** 页分别选择 **Reference Site**（参考站）与 **Site**（待标定站），左右对比视电阻率/相位曲线
3. 点击 **Cal Sensor Cal** 计算 Hx、Hy 标定幅相曲线
4. 点击 **Save Sensor Cal**，按提示输入 Hx、Hy 传感器编号，保存至程序目录下 `CalibrationFiles/RMT/`（`.CAL` 文件）

> 生成的 `.CAL` 标定需在后续 FFT 或测段标定配置中与对应传感器匹配使用。

---

## 🔊 滤波处理

### 工频陷波滤波

消除 50/60 Hz 工频干扰，可在降采样预处理或专用降采样工具中配置：

```mermaid
graph TB
    A[原始信号 含50Hz] --> B[陷波滤波器]
    B --> C[滤波后信号]
    D[基频 50Hz] --> E[谐波 100/150Hz]
    
    style A fill:#ffcdd2
    style C fill:#c8e6c9
```

**配置方式：**
1. 使用 **Tools → ATTS Downsample** 或 **TS Process → MTU Downsample** 打开降采样工具
2. 勾选工频滤波选项，设置基频（50 Hz 或 60 Hz）及谐波数量
3. 执行降采样或预处理

> 日常 FFT 处理中的工频抑制主要通过 Process Schema 的预处理参数配合降采样流程实现，无独立的「处理 → 滤波器」菜单。

### 其他滤波

| 类型 | 用途 |
|:---|:---|
| 高通滤波 | 去除低频漂移 |
| 低通滤波 | 降采样前抗混叠 |

---

## 降采样处理

### 功能说明

将高采样率数据降采样到目标采样率：

```mermaid
graph LR
    A[高采样率 24000Hz] --> B[低通滤波]
    B --> C[抽取采样]
    C --> D[降采样 2400Hz]
    
    style A fill:#e3f2fd
    style D fill:#c8e6c9
```

### 使用方法

| 数据类型 | 菜单入口 |
|:---|:---|
| ATTS 数据 | **Tools → ATTS Downsample** |
| Phoenix MTU 数据 | **TS Process → MTU Downsample** |

> **TS Process** 为顶栏独立菜单（与 Tools 并列）。其中 MSSA 等高级功能本手册从略。

1. 从上述菜单打开降采样工具
2. 选择源数据文件或目录
3. 设置目标采样率及滤波参数
4. 执行降采样

---

## 批量处理

```mermaid
graph TB
    A[选择测段或工区] --> B[右键 FFT Process]
    B --> C[配置 Process Schema]
    C --> D[后台并行处理]
    D --> E[线程选项卡监控]
    
    style A fill:#e3f2fd
    style D fill:#fff8e1
    style E fill:#c8e6c9
```

### 批量 FFT

FFT 入口因层级不同，行为略有差异：

| 层级 | 菜单 | 行为 |
|:---|:---|:---|
| **测点** | **FFT Process** | 仅处理当前测点 |
| **测段** | **FFT Process** 子菜单 | **All Sites** / **Left** / **All Sites (Same Calibration)** |
| **工区** | **FFT Process** | 处理工区内**全部测段、全部测点**（无子菜单） |
| **工程** | **FFT Process All** | 处理整个工程内所有测点 |

**测段级操作步骤：**

1. 右键**测段** → **FFT Process**，选择子菜单项
2. 子菜单含义：
   - **All Sites** — 处理测段内全部测点（已有 FC 的测点也会重新 FFT）
   - **Left**（中文界面：**剩余测点**）— 仅处理**尚无 FC 文件**的测点（补处理新增或失败的测点）
   - **All Sites (Same Calibration)**（中文界面：**全部测点 (同标定)**）— 以测段**列表中第一个测点**的系统响应/标定为模板，统一标定后批量 FFT；**仅适用于 Phoenix 类测点**，且首测点须已关联有效 CLB/CLC，否则处理中止

> **同标定提示**：「第一个测点」指测段内部列表顺序（与工程树显示一致）。若需指定某测点为标定模板，可先用 **Sort Sites** 将其排到最前（见 [第 3 章 · 测点排序](../chapters/chapter3.md#测点排序)）。
3. 在弹出的 Process Schema 对话框中确认参数
4. 在 **ViewTab → Threads** 查看进度

**工区 / 工程级**：右键工区 **FFT Process**，或右键工程 **FFT Process All**，确认参数后直接批量处理，无 All Sites / Left 子菜单。

---

## 🚀 标准处理流程

```mermaid
graph TB
    A[导入原始数据<br/>.tbl/.mxsite/.lemi] --> B[检查数据质量<br/>Time Series Viewer]
    B --> C[⚙️ 设置FFT参数<br/>窗函数/FFT长度/重叠率]
    C --> D[▶️ 执行FFT计算<br/>生成傅里叶系数]
    D --> E[📐 应用标定<br/>CLB/CLC校正]
    E --> F[🎯 筛选数据<br/>相干度/信噪比过滤]
    F --> G[📤 导出结果<br/>EDI/PLT/KML]
    
    style A fill:#e3f2fd
    style B fill:#e8f5e9
    style C fill:#fff8e1
    style D fill:#f3e5f5
    style E fill:#e0f7fa
    style F fill:#fce4ec
    style G fill:#fff3e0
```

**简化流程：** 1. **📥 导入数据** → 2. **🔍 检查数据质量** → 3. **⚙️ 设置FFT参数** → 4. **▶️ 执行FFT** → 5. **📐 应用标定**
### 数据检查要点

- 查看时间序列是否完整
- 检查是否有明显噪声
- 确认采样率正确

### 强干扰环境建议

- 启用工频陷波滤波
- 使用远参考道（RE/RH/REH）
- 采用稳健估计方法（Regression-M或Repeated Median）
- 启用自动筛选


---

## Edit Spectrum（频谱编辑）

FFT 完成后，右键测点 → **Edit Spectrum** 进入单测点精细处理：查看视电阻率/相位、剔除坏频点、配置远参考与 Robust 估计。

```mermaid
flowchart LR
    A[FFT Process] --> B[Edit Spectrum]
    B --> C[筛选频点 MD/GA]
    C --> D[Save All]
    D --> E[Export EDI]
```

| 要点 | 说明 |
|:---|:---|
| 前置条件 | 须先完成 **FFT Process** |
| 核心操作 | **Delete Freq**、**MD**、**GA**、**Advanced → Auto Select** |
| 远参考 | 参考站 **Set as Group Remote Site**（批量预处理）→ **Edit Spectrum** 选 **RR Schema** |
| 详细步骤 | 见**第六章「数据筛选与估计」** |
| 导出 | **Save All** 后右键 **Export EDI → Impedance**（见第七章） |

Phoenix 多采样率在编辑器中以颜色区分：TS2（蓝）24000 Hz、TS3（绿）2400 Hz、TS4（黄）150 Hz、TS5（红）15 Hz。

### 常见问题

| 问题 | 解决方案 |
|:---|:---|
| Edit Spectrum 无法打开 | 测点须已有 FC：先 **FFT Process** 或 **Load FC** |
| 曲线脱节严重 | 筛选坏点，尝试 Robust 估计 |
| 远参考无改善 | 确认已执行 **Set as Group Remote Site**、参考站与本地站时间重叠，并在编辑器中勾选远参考 |
| 相干度偏低 | 检查接地、延长采集或合并 FC |
