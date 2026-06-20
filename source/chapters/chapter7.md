# 结果输出与可视化

本章介绍MTDP中数据处理结果的查看、导出和可视化功能。

---

## 数据图表查看

### 视电阻率/相位曲线

1. 在工程树中**单击**要查看的测点
2. 切换到 **ViewTab → Curve** 选项卡
3. 查看视电阻率（ρa）和相位（φ）曲线

**常用显示选项：**
- 切换 XY/YX 分量
- 显示/隐藏误差棒（**Advanced... → Display Settings** 中勾选 ErrorBar）
- 鼠标滚轮缩放、左键拖动平移

### 多测点曲线对比

1. 选择菜单 **Tools → 多测点曲线对比**
2. 在对话框中从**整个工程**的测点列表里勾选要对比的测点
3. 多条曲线叠加显示在同一图表中

> 日常单测点查看在 **ViewTab → Curve** 中完成；跨测点对比使用 **Tools → 多测点曲线对比**。

---

## EDI 格式导出

导出前请确认：测点已完成 **FFT Process**，并在 **Edit Spectrum** 中完成筛选与估计。

```mermaid
graph TB
    A[完成 FFT + Edit Spectrum] --> B{导出层级}
    B --> C[测点右键 Export EDI]
    B --> D[测段右键 Export EDIs]
    B --> E[工区右键 Export EDI]
    C --> F[选择格式并保存]
    D --> F
    E --> F
```

![EDI 导出入口示意](../_static/images/edi_export_flow.png)

### 支持的 EDI 格式

| 子菜单 | 含义 | 典型用途 |
|:---|:---|:---|
| **Impedance** | 阻抗张量 EDI（ZTEDI） | 反演软件最常用 |
| **Spectrum** | 频谱数据 EDI（SpeEDI） | 含功率谱等信息 |
| **MTpy Format** | MTpy 兼容格式 | Python MTpy 处理 |
| **PLT** | 含视电阻率/相位段 | 绘图软件直接读取 |

### 单测点导出

1. 右键测点 → **Export EDI**
2. 选择 **Impedance** / **Spectrum** / **MTpy Format** / **PLT**
3. 在文件对话框中指定保存路径与文件名

> 单测点导出不弹出 **Data Quality** 筛选框；批量导出（测段/工区/工程）才会询问。

### 测段批量导出

1. 右键测段 → **Export EDIs**
2. 选择导出格式（Impedance、Spectrum、MTpy Format、PLT）
3. 选择输出目录
4. 弹出确认框时选择导出范围：
   - **是** — 仅导出 **Data Quality** 为 Perfect / Good / Well / Qualified 的测点（等级 0–3）
   - **否** — 仅导出 **Unqualified**（等级 4）的测点

系统为每个符合条件的测点生成一个 EDI 文件。

### 工区/工程级导出

批量 EDI 导出（测段 **Export EDIs**、工区/工程 **Export EDI**）均会弹出 **Data Quality** 确认框：**是** = 等级 0–3，**否** = 等级 4（Unqualified）。

| 层级 | 菜单 | 输出结构 |
|:---|:---|:---|
| 测段 | **Export EDIs** → Impedance 等 | `{输出目录}/{测点名}.EDI` |
| 工区 | **Export EDI** | `{输出目录}/{测点名}.EDI`（工区内全部测段；**不同测段同名测点会互相覆盖**） |
| 工程 | **Export EDI** | `{输出目录}/{工区名}/{测段名}/{测点名}.EDI` |
| 工程 | **Export EDI (Flat)** | `{输出目录}/{工区名}-{测段名}-{测点名}.EDI`（同一目录扁平存放） |

### 导出前检查

| 检查项 | 建议 |
|:---|:---|
| FFT 状态 | 测点已完成 FFT Process |
| 数据质量 | 相干度 > 0.7 再导出反演用结果 |
| 测点坐标 | HEAD 段经纬度已在测点属性中设置 |
| 磁盘空间 | 约 0.5–2 MB / 测点 |

### 其他导出

| 菜单 | 功能 |
|:---|:---|
| **Export Paint Data** | 导出绘图用参数数据（测点/测段/工区） |
| **Export Sites Info** | 测点信息汇总 |
| **Export Site Coor** | 测点坐标文本（工区级） |
| **Export KMZ** / **Export Normal KML** | 测点地理分布 |

---

### EDI 文件结构参考

```text
>HEAD
    DATAID=MTSurvey2024
    PROJECT=Area1
    SURVEY=Line1
    YEAR=2024
    MONTH=01
    DAY=15
    PROJLAT=30.5
    PROJLONG=120.5
    PROJELEV=150.5
    ACQBY=MTTeam
    FILEBY=MTDP v1.9.5

>INFO
    MAXSITES=1
    UNITS=M
    ELEVUNIT=METERS
    COORDINATE=Geographic

>DEFINEMEAS
    MAXCHAN=5
    MAXFREQ=30
    UNITS=M
    REFTIM=2024-01-15 00:00:00

>SITE
    BIRPTIM=24
    LAT=30:15:30
    LONG=120:34:12
    ELEV=150.5
    ANGLE=0

>FREQ
    100.0000
    80.0000
    ...

>MTEDATA
    FREQ=100.0
    ZXXR=0.1234
    ZXXI=-0.0567
    ZXYR=1.2345
    ZXYI=-0.7890
    ZYXR=-1.4567
    ZYXI=0.8901
    ZYYR=0.0987
    ZYYI=-0.0432
    ...

>END
```

#### EDI数据段详解

| 段名 | 必需 | 内容 | 说明 |
|:----:|:----:|:-----|:-----|
| **HEAD** | 是 | 头信息 | 包含项目、日期、坐标等基本信息 |
| **INFO** | 是 | 数据说明 | 包含数据单位、坐标系统等 |
| **DEFINEMEAS** | 是 | 测量定义 | 定义通道数、频率数等 |
| **SITE** | 是 | 测点信息 | 测点坐标、角度等 |
| **FREQ** | 是 | 频率列表 | 所有频率点（Hz） |
| **MTEDATA** | 是 | MT数据 | 阻抗、倾子、误差等 |
| **END** | 是 | 结束标记 | 文件结束 |

#### MTEDATA数据字段

| 字段 | 单位 | 说明 |
|:----:|:----:|:-----|
| **FREQ** | Hz | 频率 |
| **ZXXR/ZXXI** | Ω/km | 阻抗Zxx实部/虚部 |
| **ZXYR/ZXYI** | Ω/km | 阻抗Zxy实部/虚部 |
| **ZYXR/ZYXI** | Ω/km | 阻抗Zyx实部/虚部 |
| **ZYYR/ZYYI** | Ω/km | 阻抗Zyy实部/虚部 |
| **TXR/TXI** | 无量纲 | 倾子Tx实部/虚部 |
| **TYR/TYI** | 无量纲 | 倾子Ty实部/虚部 |
| **ZXX.VAR** | - | Zxx方差 |
| **ZXY.VAR** | - | Zxy方差 |
| ... | ... | ... |

#### EDI版本兼容性

| 版本 | 特点 | 兼容软件 |
|:----:|:-----|:---------|
| **SpeEDI** | 标准格式，广泛支持 | MT-Pioneer, WinGLink |
| **ZTEDI** | 支持张量数据 | Zonge软件 |
| **MTpyEDI** | Python兼容格式 | MTpy, SimPEG |
| **SEG-EDI** | SEG标准格式 | 大多数商业软件 |

### EDI格式验证

**验证清单：**

```mermaid
graph TB
    A[打开EDI文件] --> B{文件头完整?}
    B -->|否| C[修复HEAD段]
    B -->|是| D{频率列表正确?}
    C --> B
    D -->|否| E[检查FREQ段]
    D -->|是| F{阻抗数据合理?}
    E --> D
    F -->|否| G[检查MTEDATA段]
    F -->|是| H{方差数据存在?}
    G --> F
    H -->|否| I[警告：缺少误差信息]
    H -->|是| J[✅ EDI文件有效]
    I --> J
    
    style J fill:#c8e6c9
```

**数据合理性检查：**

| 检查项 | 合理范围 | 异常处理 |
|:------:|:---------|:---------|
| **视电阻率** | 0.01 - 100000 Ω·m | 检查标定 |
| **相位** | 0° - 90° | 检查象限 |
| **方差** | < 50% | 增加叠加 |
| **频率间隔** | 对数均匀 | 检查FFT设置 |

### 其他导出格式

#### PLT 格式

PLT 用于绘图软件直接读取视电阻率/相位曲线。

1. 右键测点 → **Export EDI → PLT**，在文件对话框中指定保存路径（生成 `.PLT` 文件）
2. 测段批量：右键测段 → **Export EDIs → PLT**，选择输出目录（生成 `{测点名}.PLT`；会弹出 Data Quality 筛选确认框）

> 测段/工区级 **Export Paint Data**、**Export Sites Info**、**Export Data Quality** 等辅助导出说明见下文「批量导出功能」。

---

## 地理信息导出

### KML格式导出

**导出级别：**

| 级别 | 菜单 |
|:---|:---|
| 工程 | 右键工程 → **Export KML** |
| 工区 | **Export Normal KML** / **Export KMZ** / **Export Omap KML** |
| 测段 | **Export Normal KML** / **Export KMZ** / **Export Omap KML** |

**导出步骤：**
1. 选择要导出的工程/工区/测段
2. 右键选择相应的 KML 导出选项
3. 在保存对话框中指定路径
4. 用 Google Earth 或 OziExplorer/Omap 等软件打开查看

**三种 KML 相关格式：**

| 菜单 | 输出 | 适用场景 |
|:---|:---|:---|
| **Export Normal KML** | 标准 KML（坐标 + 测点名称） | Google Earth、QGIS 等通用 GIS |
| **Export KMZ** | KML 压缩包 | 便于分发、Google Earth 直接打开 |
| **Export Omap KML** | 基于 `OmapTemplate.kml` 模板，测点描述含曲线预览 | OziExplorer / 奥维地图等移动端 GIS |

### KMZ格式导出

KMZ是KML的压缩格式：
1. 选择工区或测段
2. 右键 **Export KMZ**
3. 选择保存位置

### KML文件结构

```mermaid
graph TB
    A[KML Document] --> B[Folder 工区]
    B --> C[Folder 测段]
    C --> D[Placemark 测点]
    D --> E[Point 坐标]
    D --> F[Style 样式]
    D --> G[ExtendedData]
    A --> H[LookAt 视角]
    
    style A fill:#e3f2fd
    style B fill:#e8f5e9
    style C fill:#fff8e1
    style D fill:#f3e5f5
    style E fill:#e0f7fa
```

- **Document**：文档容器
- **Folder**：文件夹组织
- **Placemark**：地标（测点）
- **Point**：点坐标
- **Style**：样式定义（IconStyle、LineStyle、BalloonStyle）
- **LookAt**：视角设置
- **ExtendedData**：扩展数据

---

## 坐标数据导出

1. 选择工区
2. 右键 **Export Site Coor**
3. 选择保存位置

导出内容：
- 测点名称
- 经度
- 纬度
- 高程

---

## 批量导出功能

```mermaid
graph TB
    A[Export Paint Data] --> E[测点名/坐标/MT参数]
    B[Export Data Quality] --> G[质量等级汇总]
    C[Export Site Coor] --> H[经度/纬度/高程]
    D[Export Sites Info] --> I[测点元数据]
```

### 导出方式对照

| 功能 | 保存方式 |
|:---|:---|
| **Export EDI**（单测点） | 文件对话框指定路径 |
| **Export EDIs / Export EDI**（测段/工区/工程） | 选择输出文件夹；批量 EDI 会按 **Data Quality** 筛选 |
| **Export KML / KMZ** | 保存对话框 |
| **Export Site Coor**（工区） | 保存对话框 |
| **Export Paint Data** | 自动写入数据目录（路径复制到剪贴板） |
| **Export Sites Info** | 自动写入 `SitesInfo.dat` |
| **Export Data Quality** | 自动写入 `{测段名}-DataQuality.dat` |

### Export Paint Data（绘图参数）

将处理结果导出为 `.dat` 文本，供外部绘图脚本或 GIS 使用。**无需选择保存路径**，文件写入对应数据目录，完成后路径会复制到剪贴板并弹窗提示。

| 层级 | 菜单入口 | 主要输出文件 |
|:---|:---|:---|
| **测点** | 测点右键 → **Export Paint Data** | `{测点名}-{参数名}.dat`（如 `rxy`、`ryx`、`zxyp` 等） |
| **测段** | 测段右键 → **Export Paint Data** | 汇总 `{测段名}-Paint.dat`；各频点 `{频率}-PhaseTensor.dat`；各测点参数文件；`{测段名}-Coor.dat` |
| **工区** | 工区右键 → **Export Paint Data** | 对该工区下各测段导出 `{测段名}-Paint.dat` 与各测点 `{测点名}-{参数名}.dat` |

单点文件格式：首行 `#Fre 参数名`，之后每行「频率 + 数值」。Python 绘图示例见 [绘图教程](../tutorial/plotting.md)。

### Export Data Quality（质量汇总）

与上文「数据质量控制」中说明一致：右键测段 → **Export Data Quality**，生成 `{测段名}-DataQuality.dat`。

### Export Site Coor / Export Sites Info

| 菜单 | 层级 | 保存方式 | 输出 |
|:---|:---|:---|:---|
| **Export Site Coor** | 工区 | 保存对话框 | 每行 `测点名 经度 纬度 高程` |
| **Export Sites Info** | 测段或工区 | 自动写入数据目录 | `SitesInfo.dat`（逗号分隔，每行一个测点） |

**SitesInfo.dat 字段**（按列顺序，逗号分隔）：

测点名、表文件名、Ex 电极长、Ey 电极长、采集盒 ID、Hx/Hy/Hz 传感器 ID、H 站关联、经度、纬度、高程、开始时间、结束时间

> 工区级导出汇总该工区**全部测段**测点；测段级仅含本测段。导出后数据目录路径会复制到剪贴板并弹窗提示。

---

## 曲线数据与图像导出

### 数值数据（推荐）

日常批量导出曲线参数请用 **Export Paint Data**（测点/测段/工区右键），再配合 [Python 绘图教程](../tutorial/plotting.md) 作图。

### 多测点对比导出

**Tools → 多测点曲线对比** 对话框内提供 **Export Data**（CSV）与 **Export Image**（PNG）按钮，用于跨测点对比结果。

### 图表图像

Edit Spectrum 内图表及多测点对比窗口支持导出 PNG 等位图；矢量格式（EMF/WMF）视 TeeChart 版本与窗口而定。

---

## 数据质量控制

测点有两套独立标记，用途不同：

| 功能 | 入口 | 作用 |
|:---|:---|:---|
| **Set Process Status** | 测点右键 | 切换「已处理/未处理」状态（再次点击可取消），便于在工程树中区分进度 |
| **Data Quality** | 测点右键子菜单 | 设置质量等级（Perfect → Unqualified），用于质检与批量导出 |

### 数据质量标记

在测点右键 **Data Quality** 中设置（子菜单标题会显示当前等级，如 `DataQuality: Good`）；选中测点后也可用 **Alt+数字键 1–5** 快速设级，**Alt+方向键** 逐级调整，工程树节点颜色随等级变化。

| 等级 | 说明 |
|-----|------|
| Perfect | 优秀 |
| Good | 良好 |
| Well | 较好 |
| Qualified | 合格 |
| Unqualified | 不合格 |

### 批量质量导出

1. 为各测点设置 **Data Quality** 等级
2. 右键测段 → **Export Data Quality**
3. 在测段数据目录生成 `{测段名}-DataQuality.dat`（每行 `测点名 等级号`；文件中等级号为 **1–5**，对应 Perfect→Unqualified），路径会复制到剪贴板并弹窗提示

---

## 与GIS软件联动

MTDP导出的地理数据可与以下软件联动：

```mermaid
graph TB
    A[KML/KMZ文件] --> B[Google Earth]
    A --> C[QGIS]
    A --> D[ArcGIS]
    A --> E[Global Mapper]
    
    style A fill:#e3f2fd
    style B fill:#c8e6c9
```

- **Google Earth**：查看测点空间分布
- **QGIS**：进行空间分析和制图
- **ArcGIS**：专业GIS处理
- **Global Mapper**：多格式数据集成

> **提示**：导出KML/KMZ前，请确保测点的经纬度坐标已正确设置。

---

## 工程文件备份

### 自动备份

- 每次 **Save Project** 时自动创建 `{工程名}.MTDPE-yyyy-MM-dd-hh-mm-ss` 备份
- 工程目录最多保留 **9 份**时间戳备份

也可使用 **Project → Restore AutoSave** 恢复自动保存的版本。

---

## 时间序列导出

### GMT 格式（测点）

1. 右键 Phoenix 测点 → **Export GMT TS**
2. 时间序列导出为 GMT 兼容格式，输出到测点数据目录

> 目前 **Export GMT TS** 主要支持 Phoenix 格式测点；其他仪器测点可能无法使用此功能。

### 独立时间序列转 GMT

用于不通过工程、直接打开时间序列文件的场景：

1. 选择 **Tools → TS Convert → TS -> GMT** 或 **TS -> GMT(Second)**
2. 选择 `.ts`、`.tbl` 等时间序列文件
3. 转换后的 GMT 文件保存在源文件同目录

### HTML 曲线预览

1. 右键测点 → **Export HTML**
2. 打开 HTML 导出预览窗口，查看视电阻率/相位曲线

> **Export HTML** 用于曲线预览与测试导出，并非完整的批量报告生成功能。

### RhoPlus 预测导出

完成阻抗估计后，可将 Rhoplus 相关结果导出为数据文件：

1. 右键测点 → **Export RhoPlus Predict**
2. 自动写入测点数据目录：
   - `{测点名}-Rhoplus.dat` — Rhoplus 拟合曲线
   - `{测点名}-Predict.dat` — 预测/约束结果
3. 两个文件路径会复制到剪贴板

> 与 Edit Spectrum 内 **GA → Rhoplus MOGA** 等筛选配合使用；Rhoplus 原理见第 2 章（可选阅读）。

---
