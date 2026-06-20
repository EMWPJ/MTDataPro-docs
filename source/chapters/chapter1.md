# 软件概述

## MTDP简介

### 软件定位

MTDP（Magnetotelluric Data Processing）是一款专业的MT数据处理软件，用于大地电磁测深数据的处理和分析。

**核心功能：**

- 多仪器数据格式支持
- 时间序列处理与频谱分析
- 智能数据筛选与质量评估
- MT传递函数估计
- 数据导出与可视化

### 版本信息

- **当前版本**: v1.9.5
- **运行平台**: Windows 64 位

### 主要特点

1. **多仪器支持**
   - Phoenix MTU-5/5A/5C/8A
   - Metronix ADU-06/ADU-07/MMS
   - LEMI长周期仪器
   - 国科 UltraEM Z5/Z5L/Z5-8C系列 ([www.igeoco.com](http://www.igeoco.com))
   - RMT/CASRMT格式
   - Aether (ATTS) 格式
   - EDI格式导入导出

2. **智能处理**
   - Robust稳健估计
   - 多目标遗传算法筛选
   - 马氏距离异常检测
   - AI参考曲线

3. **专业工具**
   - 完整标定系统
   - 工频滤波
   - 降采样处理
   - 批量处理

4. **辅助工具**
   - 时间序列格式转换
   - 标定文件格式转换

---

## 系统要求与安装

### 硬件要求

| 组件 | 最低配置 | 推荐配置 |
|------|---------|---------|
| CPU | 4核心 | 8核心以上 |
| 内存 | 8GB | 16GB以上 |
| 硬盘 | 10GB可用空间 | SSD, 50GB以上 |
| 显卡 | 支持OpenGL 3.0 | 独立显卡 |

### 软件要求

- 操作系统：Windows 10/11 64 位
- 运行时库：随软件压缩包一并提供（无需单独安装 Delphi 组件）

### 获取与启动

MTDataPro 为**免安装**软件：解压发布包后双击 `MTDPxxxx.exe`（注册版）或 `MTDPxxxxV.exe`（便携版）即可运行。详细步骤见 [安装说明](../intro/install.md)。

### 授权验证

| 版本 | 说明 |
|:---|:---|
| **V 版**（`MTDPxxxxV.exe`） | 解压即用，无需硬件绑定 |
| **注册版**（`MTDPxxxx.exe`） | 首次启动输入序列号，与电脑硬件绑定 |

> 注册版更换计算机需重新授权。便携版与注册版不可混用同一序列号规则，以发布包说明为准。

---

## 软件界面导览

### 主窗口布局

```mermaid
graph LR
    subgraph 左侧 DataTab
        P[Project 工程树]
    end
    subgraph 右侧 ViewTab
        M[Map]
        TS[Time Series]
        C[Curve]
        TH[Threads]
        CAL[Calibration]
    end
    P --- M
```

| 区域 | 说明 |
|:---|:---|
| **左侧 DataTab → Project** | 工程树：工程 → 工区 → 测段 → 测点；右键菜单是日常操作入口 |
| **右侧 ViewTab** | Map / Curve / Threads（默认可见）；Time Series、Calibration 选项卡在部分版本中隐藏，时序与标定请用 **Tools** 菜单独立查看器 |
| **菜单栏** | Project、Project Setting、Tools、MTDP Setting、Help |

在工程树中**单击**测点，右侧 **Curve** 视图即显示该点曲线；切换到 **Map** 选项卡时加载**工程内全部测点**位置。

![主界面布局示意](../_static/images/main_layout.png)

### 数据层次结构

MTDP采用四级层次结构组织数据：

```mermaid
graph TD
    A[工程 Project<br/>整个勘探项目] --> B[工区 WorkArea<br/>同一区域的测点集合]
    B --> C[测段 Group<br/>同一批处理的测点]
    C --> D[测点 Site<br/>单个观测点数据]
    
    A -->|包含多个| B
    B -->|包含多个| C
    C -->|包含多个| D
    
    style A fill:#e1f5fe
    style B fill:#e8f5e9
    style C fill:#fff3e0
    style D fill:#fce4ec
```

```
工程 (Project)
└── 工区 (WorkArea)
    └── 测段 (Group)
        └── 测点 (Site)
```

**各层级功能：**

| 层级 | 说明 | 典型用途 |
|-----|------|---------|
| 工程 | 最顶层容器 | 整个勘探项目 |
| 工区 | 按区域划分 | 同一区域的测点集合 |
| 测段 | 按时间/任务划分 | 同一批处理的测点 |
| 测点 | 最小数据单元 | 单个观测点数据 |

### 菜单结构

MTDP 的菜单分**顶栏主菜单**与**工程树右键菜单**。日常处理以右键菜单为主。

```mermaid
graph LR
    A[Project] --> B[Project Setting]
    A --> C[Tools]
    A --> D[MTDP Setting]
    A --> E[Help]
```

#### 顶栏主菜单（常用项）

| 菜单 | 常用项 | 用途 |
|:---|:---|:---|
| **Project** | New / Open / Save Project、Restore AutoSave | 工程新建、打开、保存与自动备份恢复 |
| **Project Setting** | Process Schema、Phoenix FFT Setting | FFT 处理方案与 Phoenix 专用参数 |
| **Tools** | 多测点曲线对比、Time Series Viewer、Calibration Viewer | 曲线对比、独立时序/标定查看 |
| **Tools** | Split/Merge Phoenix TS、Fix TBL Coordinate 等 | Phoenix 数据维护（按需使用） |
| **MTDP Setting** | Box/Sensor Calibration Dir、Manage Calibration Paths、Max Threads、语言/Language | 标定路径、并行线程数、界面语言 |
| **Help** | 使用说明、关于 | **使用说明**在浏览器打开 [在线手册](https://emwpj.github.io/MTDataPro-docs/)；**关于** 显示版本信息 |

> 本手册**不展开**正演、合成时间序列、地震/断层目录、人工源 WEM 等研发或专项功能菜单。

---

#### 右键菜单详细说明

右键菜单是MTDP中最常用的操作方式，根据选中的对象类型显示不同的操作选项。MTDP提供了四个层级的右键菜单：**项目**、**工区**、**分组**和**测点**。

##### 项目右键菜单

| 菜单 | 说明 |
|:---|:---|
| **New WorkArea** | 新建工区 |
| **Load WorkArea** | 从 `.WA` 工区包导入工区到当前工程（复制数据目录，弹出属性对话框） |
| **Expand All** / **Collapse All** | 展开/折叠工程树 |
| **FFT Process All** | 整个工程内全部测点 FFT（无子菜单） |
| **Export EDI** / **Export EDI (Flat)** | 批量导出 EDI |
| **Export KML** | 导出 KML |
| **Update** | 更新工程数据 |

##### 工区右键菜单

| 菜单 | 说明 |
|:---|:---|
| **New Group** | 新建测段 |
| **Export WorkArea** | 导出工区为 `.WA` 包（与 **Load WorkArea** 配对使用） |
| **Load Groups (Phoenix)** | 按目录批量重建测段：选父目录，**清空工区现有测段**；一级子文件夹 = 测段，其中 `.tbl` 文件 = 测点 |
| **Load New Groups** | 同上清空工区；一级子文件夹 = 测段，**二级子文件夹 = 测点**（测点名取子文件夹名，其内 `.tbl` 为头文件） |
| **Load SBF Group** | 批量加载 RMT/SBF 测段（专项格式） |
| **Paste Group** | 粘贴已复制的测段 |
| **FFT Process** | 工区内全部测点 FFT（无子菜单；细粒度选项请在测段级使用） |
| **Phoenix TsToFt** | Phoenix 时序转傅里叶系数 |
| **Edit WorkArea** / **Delete WorkArea** | 编辑/删除工区 |
| **Export EDI** | 批量导出阻抗 EDI |
| **Export Paint Data** | 导出绘图参数 |
| **Export Sites Info** / **Export Site Coor** | 测点信息/坐标 |
| **Export Project** | 将当前工区导出为**独立工程**：选择目标目录后生成 `MTDPProject` / `MTDPData` 子目录及新 `.MTDPE` 工程文件 |
| **Export KMZ** / **Export Omap KML** / **Export Normal KML** | 地理格式导出 |
| **UpdateTBL** | 将测点属性（坐标、传感器、电极长度等）写回 Phoenix `.tbl`（首次修改前自动备份为 `.tbl.backup`） |

##### 测段（Group）右键菜单

测段右键是日常批量操作的主要入口。

**测点加载**

| 菜单 | 说明 |
|:---|:---|
| **Load Sites** | 加载测点（**会清空测段内已有测点**，需确认覆盖） |
| **Load Sites (Append)** | 追加加载，保留已有测点 |
| **Load EDIs** / **Append EDI Site** | 从 EDI 导入（前者清空测段，后者追加） |
| **Load Dir Phoenix Sites** | 按子目录批量加载 Phoenix：子文件夹名 = 测点名（**会清空测段**） |
| **Load Source Sites** / **(Append)** | 双源 X/Y 文件加载 |
| **Load Multiple Files Site** / **(Append)** | 多文件合并为一个测点 |
| **Batch Import MTU (Recursive)** | 递归搜索 `recmeta.json` 导入 MTU-5C/8A（**会清空测段**） |
| **Load KML Coordinate** | 测段右键；从 KML Point 导入坐标（测点名须包含 Placemark 名） |
| **Paste Site** / **Paste Sites From Group** | 粘贴测点（单点加 `Copy` 后缀并弹属性框）/ 粘贴已复制测段内全部测点（保留原名，重名加数字） |

**批量整理**

| 菜单 | 说明 |
|:---|:---|
| **Rename Sites → Add Prefix** / **Add Suffix** | 批量加前缀/后缀（同步重命名测点数据目录） |
| **Sort Sites** | 按纬度/经度/名称/起止时间排序（Positive 升序 / Reverse 降序） |
| **Set Channels As First** | 统一通道顺序 |
| **Set E Length As First** | 统一电极长度 |
| **Set Rotate As First** | 统一旋转角 |
| **Update Site H** | 批量 H 站 FC 合并到 E 测点 |
| **Edit Site Table** | 表格编辑测点属性 |

**数据处理**

| 菜单 | 说明 |
|:---|:---|
| **FFT Process** | **All Sites** / **Left** / **All Sites (Same Calibration)**（后者见第 5 章，Phoenix 专用） |
| **Phoenix TsToFt** | Phoenix 时序转 FT |
| **Phoenix Robust Process** | Phoenix 专用稳健处理（专项，一般用户用 Edit Spectrum 即可） |
| **Group Inter Calibration** | 根据测段内参考站与待标定站阻抗曲线推算磁棒 `.CAL` 标定（详见 [第 5 章 · 测段互标定](chapter5.md)） |

**导出与视图**

| 菜单 | 说明 |
|:---|:---|
| **Export EDIs** | Impedance / Spectrum / MTpy / PLT（批量导出时按 **Data Quality** 筛选） |
| **Export Paint Data** | 绘图参数 |
| **Export KMZ / KML** | 地理分布 |
| **Export Sites Info** / **Export Data Quality** | 元数据与质量汇总 |
| **Append To Map** | 测段右键；向 Map 视图追加该测段测点（常用于 Clear 后只显示部分测段） |
| **Edit Group** / **Delete Group** / **Copy Group** | 测段管理 |
| **Import Sites Distant For Paint** | 导入绘图用远点 |

##### 测点右键菜单

测点（Site）右键菜单用于单点操作：

**测点管理与编辑**

| 菜单 | 说明 |
|:---|:---|
| **Edit Site** | 编辑测点属性（名称、坐标、通道等） |
| **Copy** / **Delete** | 复制或删除测点 |
| **Set Process Status** | 切换测点「已完成/未完成」标记（再次点击可取消） |
| **Rotate Restore** | 通道旋转恢复 |

**数据处理**

| 菜单 | 说明 |
|:---|:---|
| **FFT Process** | 单测点 FFT 计算 |
| **Edit Spectrum** | 打开频谱编辑（筛选、估计）——**日常请用此项** |
| **New Spectrum Editor** | 新版编辑器（功能未完成，请勿用于生产） |
| **Load FC** | 从外部选择已有傅里叶系数（`.STFC`），写入当前测点并自动生成 **Normal Edit** 结果，适用于跳过 FFT、直接导入 FC 的场景 |

**远参考与测点类型**

| 菜单 | 说明 |
|:---|:---|
| **Set as Group Remote Site** | 以当前测点为远参考，批量预处理测段内其余测点（后台线程） |
| **Set H Site** / **Set as Group H Site** | 单点指定 H 站 / 以 H 测点批量合并到测段内其余测点（详见 [第 3 章](chapter3.md)） |
| **EH Type** | 分量组合：E+H / E / H / Only Hz |

**数据质量**

| 菜单 | 说明 |
|:---|:---|
| **Data Quality** | Perfect / Good / Well / Qualified / Unqualified |

**导出**

| 菜单 | 说明 |
|:---|:---|
| **Export EDI** | Impedance / Spectrum / MTpy Format / PLT |
| **Export Paint Data** | 绘图用参数数据 |
| **Export GMT TS** | GMT 格式时间序列（主要支持 Phoenix） |
| **Export HTML** | 曲线 HTML 预览 |
| **Export RhoPlus Predict** | 导出 `{测点名}-Rhoplus.dat` 与 `-Predict.dat` 至测点数据目录 |

##### 使用建议

1. **批量操作优先在测段层级**：FFT、导出 EDI 等用测段/工区右键更高效
2. **处理顺序**：Load Sites → FFT Process → Edit Spectrum → Export EDI
3. **远参考**：参考站右键 **Set as Group Remote Site** 批量预处理 → **Edit Spectrum** 中勾选远参考并选 Robust 方案
4. **质量标记**：处理完成后设置 **Data Quality**，便于筛选导出

---

## 工程文件结构

### 目录组织

```
ProjectName/
├── ProjectName.MTDPE       # 工程主文件（加密）
├── Configurations/         # 配置文件
│   ├── MTDP.SETTING       # 软件设置
│   └── Lang/              # 语言文件
├── CLB/                    # 电场盒标定
├── CLC/                    # 磁传感器标定
└── temp/                   # 临时文件
```

### 自动备份

MTDP自动维护工程备份：

- 每次 **Save Project** 时，当前工程文件会轮转备份为 `{工程名}.MTDPE-yyyy-MM-dd-hh-mm-ss`
- 工程目录最多保留 **9 份**时间戳备份（超出时删除最旧文件）

---

## 快速入门教程

### 5分钟完成数据处理

**流程概览：**

```mermaid
graph LR
    A[创建工程] --> B[创建工区/测段]
    B --> C[导入数据]
    C --> D[FFT处理]
    D --> E[数据筛选]
    E --> F[导出结果]
    
    style A fill:#e3f2fd
    style B fill:#e8f5e9
    style C fill:#fff8e1
    style D fill:#f3e5f5
    style E fill:#e0f7fa
    style F fill:#fce4ec
```

**详细步骤：**

**步骤1：创建工程**

1. **Project → New Project**
2. 设置工程名称和保存位置

**步骤2：创建工区和测段**

1. 右键工程 → **New WorkArea**
2. 右键工区 → **New Group**

**步骤3：导入数据**

1. 右键测段 → **Load Sites**
2. 选择数据目录并确认导入

**步骤4：FFT 处理**

1. 右键测段 → **FFT Process → All Sites**

**步骤5：频谱筛选与估计**

1. 右键测点 → **Edit Spectrum**
2. 筛选异常频点，选择估计方法

**步骤6：导出结果**

1. 右键测点 → **Export EDI → Impedance**

---

## 常见工作流程

### 标准MT数据处理流程

```mermaid
graph TB
    subgraph 准备阶段
        A1[创建工程] --> A2[设置标定路径]
        A2 --> A3[导入时间序列]
    end
    
    subgraph 处理阶段
        A3 --> B1[FFT处理]
        B1 --> B2[远参考处理]
        B2 --> B3[Robust估计]
    end
    
    subgraph 质控阶段
        B3 --> C1[数据筛选]
        C1 --> C2[质量评估]
        C2 --> C3{质量达标?}
        C3 -->|否| C4[RMSMR迭代]
        C4 --> C1
    end
    
    subgraph 输出阶段
        C3 -->|是| D1[导出EDI]
        D1 --> D2[反演解释]
    end
    
    style A1 fill:#e3f2fd
    style B1 fill:#e8f5e9
    style C1 fill:#fff8e1
    style D1 fill:#c8e6c9
```

### 远参考处理流程

**适用场景**：有远参考站数据，需要消除本地噪声

**步骤：**

1. **准备远参考数据**
   - 确保远参考站与测站时间同步
   - 检查GPS时钟是否一致

2. **关联远参考**
   - 参考站右键 → **Set as Group Remote Site**（批量预处理测段内其余测点，后台线程）

3. **频谱处理**
   - 本地站 **Edit Spectrum** 中勾选远参考站并选择 Robust 估计

### RMSMR强干扰处理流程

**适用场景**：强干扰环境，常规方法效果不佳

```mermaid
graph LR
    A[原始数据] --> B[FFT处理]
    B --> C[远参考+Robust]
    C --> D{质量检查}
    D -->|不达标| E[RMSMR迭代]
    E --> F[多参数筛选]
    F --> G[Rhoplus约束]
    G --> D
    D -->|达标| H[导出结果]
    
    style A fill:#ffcdd2
    style H fill:#c8e6c9
```

**RMSMR参数设置：**

| 参数 | 推荐值 | 说明 |
|:----:|:------:|:-----|
| 相干度阈值 | 0.7 | 低于此值的数据被剔除 |
| 残差阈值 | 2.0σ | 残差超过此值降权 |
| 最大迭代次数 | 10 | 根据效果调整 |

### 批量处理流程

**适用场景**：多个测点需要相同处理

**步骤：**

1. **设置处理模板**
   - 对单个测点进行完整处理
   - 保存FFT参数为模板

2. **批量处理**
   - 右键测段 → **FFT Process → All Sites**

3. **批量导出**
   - 右键工区 → **Export EDI**

### 数据质量评估流程

**检查清单：**

```mermaid
graph TB
    A[开始评估] --> B{视电阻率曲线光滑?}
    B -->|否| C[检查异常频点]
    B -->|是| D{相位30°-60°?}
    C --> E[筛选/剔除]
    E --> B
    D -->|否| F[检查近场干扰]
    D -->|是| G{相干度>0.7?}
    F --> H[剔除异常频段]
    H --> D
    G -->|否| I[增加叠加/筛选]
    G -->|是| J{误差棒<30%?}
    I --> G
    J -->|否| K[增加数据量]
    J -->|是| L[✅ 质量合格]
    K --> A
    
    style L fill:#c8e6c9
```

### 典型应用场景

| 场景 | 推荐流程 | 注意事项 |
|:-----|:---------|:---------|
| **深部探测** (>10km) | 长时间观测 + 远参考 + 低频筛选 | 确保低频数据充足 |
| **浅部探测** (<1km) | 短时间观测 + 高频处理 | 注意文化噪声 |
| **城市环境** | RMSMR + 严格筛选 | 可能需要夜间观测 |
| **矿区勘探** | 多次观测 + 远参考 | 注意矿山电磁干扰 |
| **地热勘探** | 宽频带处理 | 关注低阻异常 |

---

## 软件配置建议

### 推荐设置

| 设置项 | 推荐值 | 说明 |
|:------:|:------:|:-----|
| **最大线程数** | CPU核心数 | 充分利用多核性能 |
| **FFT窗长度** | 4096点 | 平衡频率分辨率和时间分辨率 |
| **标定路径** | 工程目录下的CLB/CLC文件夹 | 便于管理 |
| **自动保存间隔** | 10分钟 | 防止数据丢失 |

### 性能优化

**处理大量数据时：**

1. 关闭不必要的图表窗口
2. 减少实时预览
3. 使用批量处理代替单点处理
4. 确保足够的磁盘空间

---

## 获取帮助

- 菜单 **Help → 使用说明** 在浏览器中打开 [MTDataPro 在线手册](https://emwpj.github.io/MTDataPro-docs/)
- **Help → 关于** 查看软件版本
- 遇到问题请查看 [常见问题FAQ](../appendices/appendixD)
- 联系技术支持获取帮助
