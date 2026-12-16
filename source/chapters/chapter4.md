# 仪器数据支持

```{admonition} 本章要点
:class: keypoints
- 导入在**分组**上右键：**Load Sites**（清空分组后导入）或 **Load Sites (Append)**（追加）。
- 软件按文件扩展名自动识别仪器类型，导入时不用选品牌。
- 标定文件要与采集盒、传感器的序列号对应，并放在 **MTDP Setting** 配置的标定目录下。
- 一个目录下有多个 Phoenix 测点时，用 **Load Dir Phoenix Sites** 批量导入（子文件夹 = 测点）。
- 导入后先用 **Tools → Time Series Viewer** 看一眼波形，再右键 **FFT Process**（见[第 5 章](chapter5.md)）。
```

本章介绍 MTDataPro 支持的各类仪器数据格式及其导入方法。所有导入操作都在**分组**上通过右键菜单完成。

## 导入方式总览

![分组右键 → 加载测点：文件对话框](../_static/images/shots/ch4_01_load_sites.png)

```mermaid
flowchart LR
    Q{"你的数据是哪种情况？"} --> C1["单个测点的<br/>数据文件"]
    Q --> C2["成批的测点"]
    Q --> C3["已有处理结果"]
    C1 --> L1["Load Sites<br/><small>会先清空分组里已有的测点</small>"]
    C1 --> L2["Load Sites (Append)<br/><small>保留已有测点，追加导入</small>"]
    C1 --> L3["Load Multiple Files Site<br/><small>多个文件合并成一个测点</small>"]
    C2 --> L4["Load Dir Phoenix Sites<br/><small>子文件夹 = 测点（Phoenix）</small>"]
    C2 --> L5["Batch Import MTU (Recursive)<br/><small>MTU-5C / 8A</small>"]
    C3 --> L6["Load EDIs<br/>Append EDI Site"]
    class Q start
    class L1,L4 warn
    class L2 key
```

| 右键菜单（英文） | 中文含义 | 适用场景 |
|:---|:---|:---|
| **Load Sites** | 加载测点 | 选择数据文件；**会清空分组内已有测点**（确认后删除全部测点及数据目录） |
| **Load Sites (Append)** | 追加加载 | 向分组添加测点，保留已有测点 |
| **Load Dir Phoenix Sites** | 按目录加载 Phoenix | 每个子文件夹 = 一个测点（测点名 = 文件夹名，取其中第一个 `.tbl`）；**会清空分组** |
| **Load EDIs** | 加载 EDI | 导入 EDI 测点；**会清空分组** |
| **Append EDI Site** | 追加 EDI | 追加 EDI 测点，保留已有测点 |
| **Load Multiple Files Site** | 多文件合并测点 | 多文件合并为一个测点；**会清空分组** |
| **Load Multiple Files Site (Append)** | 追加合并测点 | 保留已有测点，新增一个合并测点 |
| **Batch Import MTU (Recursive)** | 递归导入 MTU | 递归搜索 `recmeta.json`；**会清空分组** |

```{admonition} 注意：覆盖还是追加
:class: warning
带 **(Append)** 后缀的菜单保留已有测点；以下菜单在确认后会**清空分组内全部测点**：**Load Sites**、**Load EDIs**、**Load Dir Phoenix Sites**、**Load Multiple Files Site**、**Batch Import MTU (Recursive)**。对应追加菜单：**Load Sites (Append)**、**Append EDI Site**、**Load Multiple Files Site (Append)**。
```

> 软件根据文件扩展名自动识别仪器类型，**无需**在导入时手动选择仪器品牌。识别规则见本章末尾「支持的文件格式」表。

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

### 数据导入步骤

![“加载测点”支持的数据文件类型（文件名框右侧的下拉列表）](../_static/images/shots/ch4_03_file_types.png)

```mermaid
flowchart LR
    A["右键分组<br/>Load Sites"] --> B["选 .tbl 文件<br/><small>同目录的 .ts 数据一起读入</small>"]
    B --> C["测点出现在工程树<br/><small>一个 .tbl 对应一个测点</small>"]
    C --> D["Time Series Viewer<br/><small>看一眼五通道波形</small>"]
    class A start
    class C result
```

1. 右键分组 → **Load Sites**（单文件/多文件）或 **Load Dir Phoenix Sites**（按子目录批量）
2. 在文件对话框中选择 `.tbl`、`.ts` 等 Phoenix 数据
3. 导入后用 **Tools → Time Series Viewer** 检查五通道波形
4. 确认 **MTDP Setting → Box/Sensor Calibration Dir** 已配置标定路径

> `.tbl` 中记录了磁偏角（`DECL` 字段）的测点，加载时会**自动读入并启用磁偏角校正**，见 [第 3 章 · 磁偏角](chapter3.md#磁偏角decl)。

> 同一分组需**统一标定**批量 FFT 时，用分组 **FFT Process → All Sites (Same Calibration)**；须保证分组**第一个测点**标定完整（详见[第 5 章](chapter5.md)）。

### 工区级批量建分组（Phoenix）

![分组右键 → 加载 Phoenix 测点目录：选择存放测点数据的文件夹](../_static/images/shots/ch4_02_load_dir.png)

若已有按文件夹整理好的 Phoenix 数据，可在**工区**右键一次性重建全部分组（**会清空工区现有分组**）：

| 菜单 | 适用目录结构 |
|:---|:---|
| **Load Groups (Phoenix)** | 每个分组一个文件夹，文件夹内直接放各测点 `.tbl` |
| **Load New Groups** | 每个分组一个文件夹，其下每个测点再占一个子文件夹（测点名 = 子文件夹名） |

详见 [第 3 章 · 工区操作](chapter3.md#工区操作)。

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

```{admonition} 提示
:class: tip
确保标定文件与采集盒序列号匹配。
```

### 原始数据质量中心

建议在 FFT 前检查原始记录。打开 **工具 → 原始数据质量中心**，或右键 Phoenix 测点，选择 **Phoenix 原始数据检查**。从测点进入时，软件会带入可用的 TBL 文件。也可点击 **选择 TBL** 一次选择同一目录下的多个测点。

1. 确认同名 TS2～TS5 文件与 TBL 在同一目录。质量中心支持 32 字节记录头、24 位计数的 Phoenix 时序。混合数据中的 TS6 和 LTS6 会单独提示未检查。
2. 按需添加标定目录。软件先查测点目录，再按输入框中的目录顺序查找 CLB 与 CLC，多个目录用分号分隔。点击 **开始检查**。取消时仅保留已完成的测点。
3. 先看上表各道有效记录百分比，再点选测点查看严重程度最高的异常。若排查电场断道，在筛选框输入 **Ey** 或 **ZERO**。输入 **BAND_SUMMARY** 可查看各档有效记录和有效时长。**NO_VALID_WINDOWS** 表示该档该道没有有效记录。
4. 选中异常记录，底部会显示原始计数和去均值后的 Hann 单边功率谱。用右侧通道下拉框切换同一条记录的 Ex、Ey、Hx、Hy、Hz，区分单道异常和多道同步信号。勾选 **三正弦锥窗** 可查看三组正交正弦窗的平均单边功率谱。橙色阴影标注瞬态疑点，标题给出最强疑点相对记录起点的时段与峰值频率。请结合其他通道核实来源。该选项只改变预览，不会删除样点或修改 FFT 方案。记录内容变化后需要重新检查。
5. 筛选 **CAL**，点选已匹配的标定文件，再点 **查看标定曲线**。按采样档查看原表频点。仪器槽位 CH1、CH2 等与物理通道的对应关系以当前 TBL 为准。
6. 点击 **导出报告** 保存 JSON，包括文件路径、通道统计、记录号、时间、诊断依据和建议。对外分享前请检查其中的本机路径。

#### 从原始记录计算 DPSS 联合谱

选中一个 TBL，点击 **DPSS 联合谱…**，设置时间半带宽积 NW 和目标频率，确认 CSV 的保存位置。计算期间可以取消。该操作读取所选测点的整份 TS3，应用原生标定，并按记录汇总五道的自谱、互谱和相干平方，从谱矩阵求取四个阻抗和两个倾子分量。

- 支持每条记录一秒、采样率 2400 Hz 的五道 Phoenix TS3 以及含 Ez 的六槽布局。其他记录格式仍可使用原有 FFT 流程。
- NW 取 2～5 的整数，默认 3，对应 5 个锥窗。增大 NW 会扩大平滑范围。输入严格递增的整数 Hz，用英文逗号分隔，例如 `20,40,60,120,240,320,480`。中心频率须大于 NW、小于 1200 − NW，请避开标定陷波及其邻域。
- 检查 CSV 中的有效记录数、`solved` 与 `jackknife`。求解退化或删去任一锥窗后求解失败时，对应数值留空。`nominalDOF` 假设记录独立，`_jkVar` 描述删锥窗后的波动，未覆盖时间相关性和标定系统误差。
- 检查前后半段记录数 `earlyUsed` 和 `lateUsed`。按清洗前的时间顺序分段，两段各至少有两条有效记录且均可求解时，`splitAvailable` 为 1。Zxy、Zyx 中任一分量前后复数差的模超过两段模长均值的 50% 时，`splitWarning` 提示复核。该阈值只用于筛查时段差异。即使删锥窗误差很小，也需要复核这类频点。
- 本功能计算本站联合谱。普通 FFT 的 Slepian 窗仍使用 STFC 复系数汇总方式。**旧版本如果使用 Slepian 得到了全零 STFC，请从原始记录重新计算。** 默认 Hann 流程保持原有设置。

**如何理解检查结果**

- 有效比例按实际检查的记录数计算，每条记录算一个窗。各档记录长度不同，详情中的累计道秒可能包含重叠时段。采集间隔需对照采集计划确认。
- 全零、恒值、削波或无效的记录不计入对应的有效记录数。尖峰、漂移和窄带峰仅提示复核。功率占比描述窗内相对强弱，弱信号也可能具有很高占比。
- 重复磁棒编号、可疑极性、标定外推和时钟状态需要结合布设记录、实际处理频段与 GPS 日志判断。诊断不会改写原始文件、手动评级或选谱结果，也不会替用户剔除处理窗。
- 每个文件中各通道每类信号异常最多列出前 128 条，超出时通过 **ISSUE_COUNT** 显示总数。少量异常记录也可能触发严重异常状态，请结合受影响通道、采样档和比例判断范围。

### Tools 菜单中的 Phoenix 辅助功能

日常导入用分组右键 **Load Sites** 即可。以下在 **Tools** 菜单中，用于数据维护：

| 菜单 | 用途 |
|:---|:---|
| **Split Phoenix TS** | 分割长时间序列 |
| **Merge Phoenix TS** | 合并多段 TS 文件 |
| **Fix TBL Coordinate** | 修正 TBL 坐标 |
| **TBL Parameter Replace** | 批量替换 TBL 参数 |
| **Phoneix TS Channel Rearrange** | 调整通道顺序 |
| **Rename Phoenix Site** | 重命名 Phoenix 测点 |
| **Time Series Viewer** | 独立查看原始波形 |

分组/工区右键 **Phoenix TsToFt** 可调用 Phoenix 专用 PFT 配置将时序转为傅里叶系数（后台线程执行，**不替代**正式 **FFT Process**；日常处理仍推荐 **FFT Process**）。任务提交后在 **ViewTab → Threads** 查看进度。

---

## Phoenix MTU-5C/8A (JSON格式)

### 支持的仪器型号

- **MTU-5C**：新一代宽带MT采集系统
- **MTU-8A**：多通道MT采集系统

### 数据导入

1. 右键分组 → **Batch Import MTU (Recursive)** 或 **Load Sites**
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
flowchart LR
    A["右键分组<br/>Load Sites"] --> B["选 .mxsite 文件<br/><small>测点索引</small>"]
    B --> C["按索引读入<br/>同目录的 .ats 数据"]
    C --> D["测点出现在工程树"]
    class A start
    class D result
```

1. 右键分组 → **Load Sites**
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
flowchart LR
    A["右键分组<br/>Load Sites"] --> B["选 .lemi / .lemijson<br/><small>长周期 .mat 也可以直接导入</small>"]
    B --> C["测点出现在工程树"]
    C --> D["Time Series Viewer<br/><small>看一眼波形</small>"]
    class A start
    class C result
```

1. 选中要导入到的分组。
2. 右键分组 → **Load Sites**，选择 `.lemi`、`.lemijson` 或 `.mat` 文件。
3. 导入后测点出现在工程树里，用 **Tools → Time Series Viewer** 看一眼波形。

### 与高频数据联合处理

```mermaid
flowchart LR
    A["高频数据<br/><small>Phoenix 等</small>"] --> C["FFT 处理<br/><small>高频段</small>"]
    B["LEMI 长周期数据"] --> D["FFT 处理<br/><small>长周期段</small>"]
    C --> E["覆盖两个频段的结果"]
    D --> E
    class A,B start
    class E result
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
| `.sbf` | SBF/RMT 测点或分组数据 |
| `.tr1` / `.tr2` / `.tr3` | RMT 时间序列分段 |
| `.rmtjson` / `.json` | CASRMT 元数据（非 recmeta.json） |
| `.rm` | RMT 相关格式 |

识别规则见本章末尾「支持的文件格式」表。

### 导入步骤

```mermaid
flowchart LR
    A["工区右键<br/>Load SBF Group"] --> C["已含频谱 / 阻抗结果"]
    B["分组右键<br/>Load Sites"] --> C
    C --> D["Curve 或精细处理<br/><small>检查曲线</small>"]
    D --> E["Export EDI"]
    class A,B start
    class E result
```

**方式一：工区批量（SBF 分组）**

1. 右键工区 → **Load SBF Group**
2. 选择 SBF 数据目录。

**方式二：分组单点/多点**

1. 右键分组 → **Load Sites** 或 **Load Sites (Append)**
2. 选择 `.sbf`、`.tr1/.tr2/.tr3`、`.rmtjson` 等文件

3. 在 **ViewTab → Curve** 或 **Edit Spectrum** 检查曲线
4. 按需 **Export EDI** 导出

> 系统响应校正由软件在导入时自动关联；若曲线异常，请确认 **MTDP Setting → Manage Calibration Paths** 已配置对应标定目录。

> **CSRMT / CNRMT 的 TR 文件**：同一测点的 `.tr1` / `.tr2` / `.tr3` 按同名自动一起读入，选中任意一个即可，FFT 时各频段分别处理。仪器改了采样率后（例如只输出 `.tr2` 400 kHz 和 `.tr3` 1248 kHz，没有 `.tr1`）同样可以直接加载和处理。

---

## Aether 仪器（ATTS 格式，专项）

> 常规 Phoenix / Metronix / LEMI 用户可以跳过本节。

### 数据导入

1. 右键分组 → **Load Sites**，选择 `.atts` 或 `.atinfo` 文件
2. 用 **Tools → Time Series Viewer** 检查波形

之后的 FFT 处理与其他仪器相同，见[第 5 章](chapter5.md)。

---

## 通用 EDI 格式

### 导入已有 EDI 数据

将外部软件处理好的 EDI 测点导入工程，便于在 MTDataPro 中查看曲线或重新导出：

| 菜单 | 说明 |
|:---|:---|
| **Load EDIs** | 导入 EDI 测点；**会清空分组内全部已有测点**（确认框提示「覆盖模式将删除当前分组下的所有测点及其数据文件」） |
| **Append EDI Site** | 追加 EDI 测点，保留已有测点 |

1. 右键分组 → **Load EDIs** 或 **Append EDI Site**
2. 选择一个或多个 `.edi` 文件
3. **Load EDIs** 需确认覆盖；**Append EDI Site** 直接追加
4. 导入后在 **ViewTab → Curve** 查看曲线，或继续 **Edit Spectrum** 编辑

> 从 EDI 导入的测点通常**无需**再执行 FFT；可直接筛选后 **Export EDI**。

---

## AGEXXL 格式（专项）

1. 右键分组 → **Load Sites**，选择 `.dat` 文件
2. 导入后用 **Tools → Time Series Viewer** 检查时序，**ViewTab → Curve** 查看曲线

---

## 支持的文件格式

软件按文件扩展名和文件内容自动识别仪器类型，导入时**不用**选择仪器品牌。各格式的识别依据如下：

| 仪器 / 格式 | 导入时选择的文件 | 数据文件 | 标定文件 |
|:---|:---|:---|:---|
| Phoenix MTU-5/5A | `.tbl`（或 `.ts`） | `.ts`、`.mt` | `.clb`、`.clc` |
| Phoenix MTU-5C/8A | `recmeta.json` | `.ts` | `.rxcal.json`、`.scal.json` |
| Metronix | `.mxsite` | `.ats`、`.atm` | `.cal` |
| LEMI | `.lemi`、`.lemijson`、`.mat`，或含 `metadata.json` 的目录 | 二进制 | `.txt` |
| SBF / RMT | `.sbf`、`.tr1` / `.tr2` / `.tr3` | 同左 | 内置 |
| CASRMT | `.rmtjson`、`.json`（非 recmeta.json） | `.json` | `.csv` |
| ATTS | `.atts`、`.atinfo` | 二进制 | `.csv` |
| AGEXXL | `.dat` | `.dat` | `.csv` |
| EDI | `.edi`、`.plt` | `.edi` | 无需 |

```{admonition} 注意
:class: warning
未授权的仪器模块，其数据格式不会出现在导入对话框的文件类型里。
```

---

## 标定文件查找机制

软件按下面的顺序查找标定文件：

| 顺序 | 搜索位置 |
|:---|:---|
| 1 | 数据文件所在目录 |
| 2 | **MTDP Setting → Manage Calibration Paths** 里配置的目录 |
| 3 | 程序目录下的 `CalibrationFiles/Text`、`CalibrationFiles/CSV` |

标定文件可以是文本格式（`.txt`：频率、幅值、相位，或频率、实部、虚部），也可以是 CSV 格式（`_CLB.csv`、`_CLC.csv`：频率、复数响应）。

配置标定路径：**MTDP Setting → Manage Calibration Paths** → 添加或删除搜索目录。

```{admonition} Phoenix MTU-5C / 8A 的标定文件
:class: warning
MTU-5C / 8A 只认 EMPOWER 导出的主机标定（`*.rxcal.json`）和磁棒标定（`*.scal.json`），原始的 `.rxcal`、`.scal` 二进制文件不能直接使用。主机和每根磁棒都必须有标定文件（磁棒编号为 0 或空白的通道除外），缺任何一项，该测点都不进行 FFT，检查结果对话框会列出缺少的文件名。标定文件可以放在数据所在目录、上表各搜索目录或它们的子文件夹里，也可以放在程序目录下的 `CalibrationFiles/MTU`。
```

---

## 多个文件合并成一个测点

一个测点的数据分成几个文件时（例如分几段记录），可以把它们合并导入为一个测点：

1. 右键分组 → **Load Multiple Files Site**（会清空分组）或 **Load Multiple Files Site (Append)**（追加）。
2. 在文件对话框里多选**同一仪器、同一格式**的文件。
3. 软件把这些文件合并成一个测点。

合并后的测点如果存在采样间断，FFT 时软件会自动合并同频点的数据，各种仪器格式通用。
