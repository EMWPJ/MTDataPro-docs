# 仪器数据支持

本章介绍 MTDP 支持的各类 MT 仪器数据格式及其导入流程。所有导入操作均在**测段（Group）**层级通过右键菜单完成。

## 导入方式总览

```mermaid
graph TB
    subgraph 通用导入
        A[Load Sites] --> A1[选择数据文件<br/>按扩展名自动识别仪器]
        B[Load Sites Append] --> B1[追加测点<br/>不清除已有数据]
    end
    subgraph 专用导入
        C[Load Dir Phoenix Sites] --> C1[按子目录批量导入 Phoenix]
        D[Load EDIs] --> D1[从 EDI 文件导入已处理结果]
        F[Load Multiple Files Site] --> F1[多文件合并为一个测点]
        G[Batch Import MTU Recursive] --> G1[递归导入 MTU-5C/8A]
    end
```

| 右键菜单（英文） | 中文含义 | 适用场景 |
|:---|:---|:---|
| **Load Sites** | 加载测点 | 选择数据文件；**会清空测段内已有测点**（确认后删除全部测点及数据目录） |
| **Load Sites (Append)** | 追加加载 | 向测段添加测点，保留已有测点 |
| **Load Dir Phoenix Sites** | 按目录加载 Phoenix | 每个子文件夹 = 一个测点（测点名 = 文件夹名，取其中第一个 `.tbl`）；**会清空测段** |
| **Load EDIs** | 加载 EDI | 导入 EDI 测点；**会清空测段** |
| **Append EDI Site** | 追加 EDI | 追加 EDI 测点，保留已有测点 |
| **Load Source Sites** | 双源 X/Y 加载 | 对话框配对 X/Y 文件；**会清空测段** |
| **Load Source Sites (Append)** | 追加双源测点 | 保留已有测点 |
| **Load Multiple Files Site** | 多文件合并测点 | 多文件合并为一个测点；**会清空测段** |
| **Load Multiple Files Site (Append)** | 追加合并测点 | 保留已有测点，新增一个合并测点 |
| **Batch Import MTU (Recursive)** | 递归导入 MTU | 递归搜索 `recmeta.json`；**会清空测段** |

> **覆盖 vs 追加**：带 **(Append)** 后缀的菜单保留已有测点；以下菜单在确认后会**清空测段内全部测点**：**Load Sites**、**Load EDIs**、**Load Dir Phoenix Sites**、**Load Source Sites**、**Load Multiple Files Site**、**Batch Import MTU (Recursive)**。对应追加菜单：**Load Sites (Append)**、**Append EDI Site**、**Load Source Sites (Append)**、**Load Multiple Files Site (Append)**。

> 软件根据文件扩展名自动识别仪器类型，**无需**在导入时手动选择仪器品牌。识别规则见本章末尾「仪器类型自动识别」表。

![Load Sites 自动识别各仪器格式](../_static/images/instrument_formats.png)

---

## Phoenix MTU-5/5A (TBL格式)

### 支持的仪器型号

- **MTU-5**：经典款MT采集系统
- **MTU-5A**：升级版本，支持更高采样率

### 数据文件

| 文件 | 说明 |
|-----|------|
| .tbl | 头文件，记录采集参数 |
| .ts | 时间序列数据 |
| .mt | 连续时间序列数据 |

### 数据导入步骤

```mermaid
graph LR
    A[创建工区与测段] --> B[Load Sites 或 Load Dir Phoenix Sites]
    B --> C[选择数据目录/文件]
    C --> D[确认导入]
    D --> E[Time Series Viewer 检查时序]
```

1. 右键测段 → **Load Sites**（单文件/多文件）或 **Load Dir Phoenix Sites**（按子目录批量）
2. 在文件对话框中选择 `.tbl`、`.ts` 等 Phoenix 数据
3. 导入后用 **Tools → Time Series Viewer** 检查五通道波形
4. 确认 **MTDP Setting → Box/Sensor Calibration Dir** 已配置标定路径

> 同一测段需**统一标定**批量 FFT 时，用测段 **FFT Process → All Sites (Same Calibration)**；须保证测段**第一个测点**标定完整（详见 [第 5 章](../chapters/chapter5.md)）。

### 工区级批量建测段（Phoenix）

若已有按文件夹整理好的 Phoenix 数据，可在**工区**右键一次性重建全部测段（**会清空工区现有测段**）：

| 菜单 | 适用目录结构 |
|:---|:---|
| **Load Groups (Phoenix)** | 每个测段一个文件夹，文件夹内直接放各测点 `.tbl` |
| **Load New Groups** | 每个测段一个文件夹，其下每个测点再占一个子文件夹（测点名 = 子文件夹名） |

详见 [第 3 章 · 工区操作](../chapters/chapter3.md#工区操作)。

**常见问题：**

| 现象 | 处理 |
|:---|:---|
| 无法识别文件 | 检查 `.tbl` 是否完整、扩展名是否正确 |
| 标定未关联 | 在 **MTDP Setting → Manage Calibration Paths** 添加 CLB/CLC 目录 |
| 波形异常 | 用 **Tools → Time Series Viewer** 单独打开原始文件排查 |

### 标定文件

| 文件 | 用途 |
|-----|------|
| CLB | 电场盒标定 |
| CLC | 磁传感器标定 |

> 💡 **提示**：确保标定文件与采集盒序列号匹配。

### Tools 菜单中的 Phoenix 辅助功能

日常导入用测段右键 **Load Sites** 即可。以下在 **Tools** 菜单中，用于数据维护：

| 菜单 | 用途 |
|:---|:---|
| **Split Phoenix TS** | 分割长时间序列 |
| **Merge Phoenix TS** | 合并多段 TS 文件 |
| **Fix TBL Coordinate** | 修正 TBL 坐标 |
| **TBL Parameter Replace** | 批量替换 TBL 参数 |
| **Phoneix TS Channel Rearrange** | 调整通道顺序 |
| **Time Series Viewer** | 独立查看原始波形 |

测段/工区右键 **Phoenix TsToFt** 可调用 Phoenix 专用 PFT 配置将时序转为傅里叶系数（后台线程执行，**不替代**正式 **FFT Process**；日常处理仍推荐 **FFT Process**）。

---

## Phoenix MTU-5C/8A (JSON格式)

### 支持的仪器型号

- **MTU-5C**：新一代宽带MT采集系统
- **MTU-8A**：多通道MT采集系统

### 数据导入

1. 右键测段 → **Batch Import MTU (Recursive)** 或 **Load Sites**
2. 选择包含 `recmeta.json` 的数据目录
3. 导入后用 **Tools → Time Series Viewer** 检查波形

---

## Metronix仪器

### 支持的仪器型号

- ADU-06
- ADU-07
- MMS系列

### 数据文件

| 文件 | 说明 |
|-----|------|
| .mxsite | **导入入口**：Metronix 测点索引文件（Load Sites 时选择此文件） |
| .ats / .atm | 测点目录内的时间序列数据（由 .mxsite 引用，通常无需单独选择） |
| .cal | 标定文件 |

### 数据导入

```mermaid
graph LR
    A[右键测段 Load Sites] --> B[选择 .mxsite 文件]
    B --> C[软件读取关联 ATS 数据]
    C --> D[Time Series Viewer 检查时序]
```

1. 右键测段 → **Load Sites**
2. 选择 `.mxsite` 文件（软件按该文件定位同目录下的 `.ats` 数据）
3. 确认 **MTDP Setting** 中 Box/Sensor 标定路径已配置
4. 用 **Tools → Time Series Viewer** 检查各通道波形

> 日常导入只需 `.mxsite`；`.ats`、`.atm` 为测点数据目录内的原始文件，无需在对话框中逐个选取。

### Metronix 维护工具（按需）

通过顶栏 **Tools → Metronix TS** 可访问数据维护功能：

| 菜单项 | 用途 |
|:---|:---|
| **Merge Metronix Site** | 合并多个 Metronix 测点 |
| **ATS->DAT** | 将 ATS 格式转换为 DAT |

> 人工源 WEM 相关菜单（Artificial Source、Natural Source 等）属专项场景，本手册从略。

---

## LEMI长周期仪器

### 数据特点

LEMI仪器适合长周期MT观测，记录周期可达数万秒。

### 数据导入

```mermaid
graph TB
    A[选择目标测段] --> B[加载LEMI测点]
    B --> C[选择.lemi目录]
    C --> D[确认通道映射]
    D --> E[执行导入]
    
    style A fill:#e3f2fd
    style D fill:#fff8e1
    style E fill:#c8e6c9
```

1. 选择目标测段
2. 右键选择 **Load Sites**，选择 `.lemi` 或 `.lemijson` 文件
3. 选择数据目录
4. 确认通道映射
5. 执行导入

### 与高频数据联合处理

```mermaid
graph LR
    A[Phoenix高频数据] --> C[FFT处理高频]
    B[LEMI长周期数据] --> D[FFT处理长周期]
    C --> E[全频段曲线]
    D --> E
    
    style A fill:#e8f5e9
    style B fill:#fff8e1
    style E fill:#c8e6c9
```

1. 分别导入高频和长周期数据
2. 分别处理两个频段
3. 导出全频段结果

### LEMI 专用工具

通过顶栏 **Tools → LEMI TS** 可访问：

| 菜单项 | 用途 |
|:---|:---|
| **Merge LEMI TS** | 合并多个 LEMI 测点时间序列 |
| **LEMI->JSON** | 将 LEMI 测点导出为 JSON |
| **JSON->LEMI** | 从 JSON 恢复 LEMI 测点 |
| **LEMI Site H Auto Restore** | 自动恢复磁场（H）通道数据 |

---

## RMT/CASRMT 格式（专项）

> **适用对象**：使用 SBF/RMT/CASRMT 仪器的用户。常规 Phoenix/Metronix/LEMI 用户可跳过本节。

RMT 类数据与标准 MT 时序处理不同：导入后往往已含或接近频谱/阻抗结果，流程以 **Load Sites → 质检 → Export EDI** 为主，无需从零做完整 FFT 流水线。

### 支持的扩展名

| 扩展名 | 说明 |
|:---|:---|
| `.sbf` | SBF/RMT 测点或测段数据 |
| `.tr1` / `.tr2` / `.tr3` | RMT 时间序列分段 |
| `.rmtjson` / `.json` | CASRMT 元数据（非 recmeta.json） |
| `.rm` | RMT 相关格式 |

识别规则见本章末尾「仪器类型自动识别」表。

### 导入步骤

```mermaid
graph LR
    A[工区 Load SBF Group] --> C[Curve / Edit Spectrum 检查]
    B[测段 Load Sites] --> C
    C --> D[Edit Spectrum 或 Export EDI]
```

**方式一：工区批量（SBF 测段）**

1. 右键工区 → **Load SBF Group**
2. 选择 SBF 数据目录或文件

**方式二：测段单点/多点**

1. 右键测段 → **Load Sites** 或 **Load Sites (Append)**
2. 选择 `.sbf`、`.tr1/.tr2/.tr3`、`.rmtjson` 等文件

3. 在 **ViewTab → Curve** 或 **Edit Spectrum** 检查曲线
4. 按需 **Export EDI** 导出

> 系统响应校正由软件在导入时自动关联；若曲线异常，请确认 **MTDP Setting → Manage Calibration Paths** 已配置对应标定目录。

---

## Aether 仪器（ATTS 格式，专项）

> 常规 Phoenix/Metronix/LEMI 用户可跳过。ATTS 数据导入与降采样流程与标准 MT 时序不同。

### 数据导入

1. 右键测段 → **Load Sites**，选择 `.atts` 或 `.atinfo` 文件
2. 用 **Tools → Time Series Viewer** 检查波形

### 降采样（预处理）

若原始采样率过高，可先降采样再进入常规 FFT 流程：

1. **Tools → ATTS Downsample**
2. 设置目标采样率与滤波参数后执行

---

## 通用 EDI 格式

### 导入已有 EDI 数据

将外部软件处理好的 EDI 测点导入工程，便于在 MTDataPro 中查看曲线或重新导出：

| 菜单 | 说明 |
|:---|:---|
| **Load EDIs** | 导入 EDI 测点；**会清空测段内全部已有测点**（确认框提示「覆盖模式将删除当前分组下的所有测点及其数据文件」） |
| **Append EDI Site** | 追加 EDI 测点，保留已有测点 |

1. 右键测段 → **Load EDIs** 或 **Append EDI Site**
2. 选择一个或多个 `.edi` 文件
3. **Load EDIs** 需确认覆盖；**Append EDI Site** 直接追加
4. 导入后在 **ViewTab → Curve** 查看曲线，或继续 **Edit Spectrum** 编辑

> 从 EDI 导入的测点通常**无需**再执行 FFT；可直接筛选后 **Export EDI**。

---

## AGEXXL 格式（专项）

1. 右键测段 → **Load Sites**，选择 `.dat` 文件
2. 导入后用 **Tools → Time Series Viewer** 检查时序，**ViewTab → Curve** 查看曲线

---

## 数据格式汇总

```mermaid
graph TB
    A1[Phoenix MTU-5/5A] --> B[MTDP内部格式]
    A2[Phoenix MTU-5C/8A] --> B
    A3[Metronix] --> B
    A4[LEMI] --> B
    A5[RMT/CASRMT] --> B
    A6[ATTS] --> B
    B --> C4[KML/KMZ]
    
    style B fill:#e3f2fd
```

| 仪器/格式 | 数据文件 | 标定文件 | 自动识别扩展名 |
|----------|---------|---------|--------------|
| Phoenix MTU-5/5A | .ts, .mt | .clb, .clc | .tbl |
| Phoenix MTU-5C/8A | .ts | .json | recmeta.json |
| Metronix | .ats, .atm | .cal | .mxsite |
| LEMI | 二进制 | .txt | .lemi, .lemijson |
| SBF | .sbf | 内置 | .sbf |
| RMT | .tr1/.tr2/.tr3 | 内置 | .tr1, .tr2, .tr3 |
| CASRMT | .json | .csv | .rmtjson, .json |
| ATTS | 二进制 | .csv | .atts, .atinfo |
| AGEXXL | .dat | .csv | .dat |
| EDI | .edi | - | .edi |

---

## 标定文件查找机制

MTDP采用多级路径搜索标定文件，确保标定文件能够被自动找到：

### 搜索顺序

| 优先级 | 搜索位置 | 说明 |
|-------|---------|------|
| 1 | 数据文件所在目录 | TBL/数据文件同目录 |
| 2 | 用户指定路径 | 设置中配置的额外路径 |
| 3 | 全局配置路径 | 默认标定目录 |
| 4 | 默认路径 | CalibrationFiles/Text 或 CalibrationFiles/CSV |

### 标定文件格式

| 格式 | 扩展名 | 内容 |
|-----|-------|------|
| 幅值相位格式 | .txt | 频率、幅度、相位 |
| CSV格式 | _CLB.csv, _CLC.csv | 频率、复数响应 |
| 实部虚部格式 | .txt | 频率、实部、虚部 |

### 配置标定路径

1. 选择 `MTDP Setting → Manage Calibration Paths`（管理标定路径）
2. 添加或删除标定文件搜索路径
3. 系统自动在配置的路径中查找标定文件

---

## 多文件加载方式

### 单文件加载

标准方式，从单个数据文件创建测点。

### 双源文件加载（X/Y源）

用于可控源 MT 等需分别指定 X、Y 源文件的测点：

1. 右键测段 → **Load Source Sites**（覆盖，清空测段）或 **Load Source Sites (Append)**（追加）
2. 在对话框中分别选择 X、Y 方向数据文件列表
3. 确认后按配对创建测点

### 多文件合并加载

将多个数据文件合并为**一个**测点：

1. 右键测段 → **Load Multiple Files Site**（覆盖，清空测段后合并为一个测点）或 **Load Multiple Files Site (Append)**（追加一个新测点）
2. 多选数据文件
3. 系统自动合并

---

## 仪器类型自动识别

MTDP根据文件扩展名自动识别仪器类型：

| 文件特征 | 识别为 |
|---------|-------|
| .tbl | Phoenix |
| recmeta.json | MTU |
| .mxsite | Metronix |
| .lemi, .lemijson | LEMI |
| .sbf | SBF |
| .tr1, .tr2, .tr3 | RMT |
| .rmtjson, .json (非recmeta) | CASRMT |
| .atts, .atinfo | ATTS |
| .dat | AGEXXL |
| .edi | EDI |

---

## 数据导入建议

### 导入前检查

- 确认数据文件完整
- 检查标定文件匹配
- 验证通道配置

### 数据组织

- 同一仪器数据放在同一目录
- 保持文件命名规范
- 备份原始数据

---

## 批量添加频点

在配置处理方案（Process Schema）时，可一次性生成多个分析频点。

**打开方式**：**Project Setting → Process Schema**，在频率列表区域右键 → **批量添加...**

### 频率生成方式

| 方式 | 说明 | 适用场景 |
|:---:|:---|:---|
| **等比分布（对数）** | 对数等间隔生成 | 宽频带探测 |
| **等差分布（线性）** | 固定频率间距 | 固定频段研究 |
| **自定义间距** | 按倍数递增 | 非均匀采样 |

### 主要参数

| 参数 | 说明 |
|:---|:---|
| 起始频率 | 频带低端（Hz） |
| 终止频率 | 频带高端（Hz） |
| 频点数量 | 生成的频点总数 |
| 频率间距 | 线性间隔值或对数倍数 |

### 生成算法示例

**等比分布**：`Freq[i] = StartFreq × (EndFreq/StartFreq)^(i/(Count-1))`，低频密集、高频稀疏，适合宽频 MT。

**等差分布**：按固定间距递增，如 10 Hz 起、间距 5 Hz → 10, 15, 20, …

---

## 频段编辑

**打开方式**：在同一 Process Schema 对话框中，左侧频段树**右键**：

| 右键菜单 | 功能 |
|:---|:---|
| **添加频段** | 新建频段（设置名称与采样率） |
| **编辑频段** | 修改已有频段参数 |

#### 采样率输入格式

支持多种分隔符格式：

| 格式 | 示例输入 | 解析结果 |
|:----:|:---------|:---------|
| 单值 | `2400` | 2400 Hz |
| 逗号分隔 | `2400, 150, 15` | 2400, 150, 15 Hz |
| 空格分隔 | `2400 150 15` | 2400, 150, 15 Hz |
| 分号分隔 | `2400;150;15` | 2400, 150, 15 Hz |
| 换行分隔 | `2400` + `150` + `15` | 2400, 150, 15 Hz |

#### 验证规则

- 频段名称不能为空
- 采样率必须大于0
- 至少输入一个采样率

---

## 分组类型设置

在 Process Schema 的**估计参数**区域，可配置数据分组方式（RR Schema）及 **Max XPRs** 阈值，用于控制频谱叠加分组策略。

### 分组类型说明

| 类型 | 说明 |
|:---:|:---|
| 平均 | 所有数据平均分组 |
| 排序 | 按相干度排序后分组 |
| 随机 | 随机方式分组 |

### MaxXPR 参数

MaxXPR（最大交叉功率比）控制分组阈值：

- 值越大：保留更多数据，但可能纳入噪声
- 值越小：剔除更多数据，结果更保守

**建议值**：保守 1.0 · 标准 1.5 · 激进 2.0
