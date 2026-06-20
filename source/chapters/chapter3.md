# 数据工程管理

## 工程结构概述

MTDP采用四级层次结构管理数据：

```
📦 工程 (Project) → 🗺️ 工区 (WorkArea) → 📋 测段 (Group) → 📍 测点 (Site)
```

### 各层级说明

| 层级 | 说明 | 典型用途 |
|-----|------|---------|
| 工程 | 最顶层容器 | 整个勘探项目 |
| 工区 | 按区域划分 | 同一区域的测点集合 |
| 测段 | 同时段采集/远参考 | 同一时段测点集合（支持远参考计算） |
| 测点 | 最小数据单元 | 单个观测点数据 |

### 支持的仪器与格式

导入时通过测段右键 **Load Sites** 等菜单选择文件，软件按扩展名自动识别类型：

| 仪器/来源 | 常见扩展名 | 加载方式 |
|:---|:---|:---|
| **Phoenix** MTU-5/5A | `.tbl`、`.ts` | **Load Sites** / **Load Dir Phoenix Sites** |
| **Phoenix** MTU-5C/8A | `recmeta.json` 等 | **Batch Import MTU (Recursive)** |
| **Metronix** | `.mxsite` | **Load Sites** |
| **LEMI** 长周期 | `.lemi`、`.bin` | **Load Sites** |
| **已处理 EDI** | `.edi` | **Load EDIs** / **Append EDI Site** |

其他专用格式（RMT、ATTS 等）属专项场景，本手册从略。

---

## 创建与管理工程

### 新建工程

1️⃣ 选择 **Project → New Project**
2️⃣ 在弹出的对话框中设置：
   - 📝 工程名称
   - 📁 保存位置
   - 📖 工程描述（可选）
3️⃣ 点击"确定"创建

### 打开已有工程

**方式 1：直接打开**
- **Project → Open Project**
- 选择 `.MTDPE` 文件

**方式 2：最近文件**
- **Project → ReOpen Project**
- 从列表中选择

### 工程属性

新建或打开工程时会弹出属性对话框；也可**双击工程树顶部的工程名称**重新编辑。

**基本信息：**

| 字段 | 说明 |
|-----|------|
| Name | 工程名称 |
| Owner | 所有者 |
| Creator | 创建者 |
| Editor | 编辑者 |
| Purpose | 工程目的 |
| Description | 描述信息 |
| Version | 版本号 |

**📁 目录配置：**

| 字段 | 说明 |
|-----|------|
| Project Directory | 工程目录 |
| Data Directory | 数据目录 |

**⏰ 时间信息（自动记录）：**

- 创建时间
- 最后编辑时间

### 人员信息

在工程属性对话框中可填写参与人员信息（姓名、机构、联系方式等），便于数据溯源。

---

## 工区管理

### 新建工区

1. 右键工程 → **New WorkArea**
2. 在对话框中设置工区名称、描述等属性

### 工区属性

右键工区 → **Edit WorkArea**，或双击工区名称，可编辑：

| 字段 | 说明 |
|-----|------|
| Name | 工区名称 |
| Description | 描述信息 |
| Owner | 所有者 |
| Surveyor | 测量员 |
| DataCollector | 数据采集者 |
| DataProcessor | 数据处理者 |

**🌍 坐标范围（可选）：**

| 字段 | 说明 |
|-----|------|
| MinLongitude | 最小经度 |
| MaxLongitude | 最大经度 |
| MinLatitude | 最小纬度 |
| MaxLatitude | 最大纬度 |

> 💡 **提示**：坐标范围可用于在地图上显示工区边界，方便数据管理和可视化。

**📊 工区统计信息：**

| 属性 | 说明 |
|-----|------|
| CreateTime | 创建时间 |
| Groups | 测段列表 |
| SiteCount | 测点总数（自动计算） |

### 工区操作

| 操作 | 菜单 |
|-----|------|
| 新建测段 | **New Group** |
| 编辑/删除 | **Edit WorkArea** / **Delete WorkArea** |
| 粘贴测段 | **Paste Group** |
| 批量 FFT | **FFT Process** |
| 导出 EDI | **Export EDI** |
| 导出坐标 | **Export Site Coor** |
| 导出工区包 | **Export WorkArea**（`.WA` 文件） |
| 导出独立工程 | **Export Project**（复制工区到新目录的 `MTDPProject` + `MTDPData`） |
| Phoenix 目录建测段 | **Load Groups (Phoenix)** 或 **Load New Groups**（均会清空工区；见下方目录结构） |
| RMT 批量导入 | **Load SBF Group**（专项场景） |

**Phoenix 工区级批量建测段**（两种目录层级，二选一）：

```mermaid
graph TB
    subgraph 方式一 Load Groups Phoenix
        A1[父目录] --> B1[测段文件夹A]
        A1 --> B2[测段文件夹B]
        B1 --> C1[site1.tbl]
        B1 --> C2[site2.tbl]
    end
    subgraph 方式二 Load New Groups
        D1[父目录] --> E1[测段文件夹A]
        E1 --> F1[测点子文件夹1<br/>内含 .tbl]
        E1 --> F2[测点子文件夹2<br/>内含 .tbl]
    end
```

| 菜单 | 目录约定 | 测点命名 |
|:---|:---|:---|
| **Load Groups (Phoenix)** | 父目录 → 子文件夹 = 测段 → 直接放 `.tbl` | 取自 `.tbl` 文件名 |
| **Load New Groups** | 父目录 → 子文件夹 = 测段 → 再一层子文件夹 = 测点 | 取自**子文件夹名** |

---

## 测段管理

### 新建测段

1. 右键工区 → **New Group**
2. 在对话框中设置测段名称与描述

### 测段属性

右键测段 → **Edit Group**，或双击测段名称，可编辑：

| 字段 | 说明 |
|-----|------|
| Name | 测段名称 |
| Description | 描述信息 |

**⚙️ 处理方案：**

测段可以关联FFT处理方案，用于后续数据处理：

| 选项 | 说明 |
|-----|------|
| 选择已有方案 | 从下拉列表中选择已创建的FFT处理方案 |
| 使用默认方案 | 不指定方案时使用系统默认参数 |

> 💡 **提示**：处理方案可在后续处理阶段修改，不影响数据导入。

### 测段批量整理

同一测段内测点较多时，可用右键批量菜单统一属性（以**第一个测点**为模板）：

| 菜单 | 用途 |
|:---|:---|
| **Rename Sites → Add Prefix** / **Add Suffix** | 批量为测点名加前缀或后缀（同步重命名数据目录）；弹出输入框，默认建议值为 `{测段名}-` 或 `-{测段名}` |
| **Sort Sites** | 按经纬度、名称、采集时间排序 |
| **Set Channels As First** | 以测段**第一个测点**为模板统一通道顺序（至少 2 个测点；第一个测点 = 列表顺序，可用 **Sort Sites** 调整） |
| **Set E Length As First** | 以第一个测点统一 Ex/Ey 电极长度（同上） |
| **Set Rotate As First** | 以第一个测点统一通道旋转角（同上） |
| **Update Site H** | 从 `.txt` 批量将 H 测点 FC 合并到 E 测点 |
| **Edit Site Table** | 表格批量编辑（见下文） |

### 测段的远参考意义

测段的核心作用是**将同时段采集的测点集合在一起**，以便进行远参考站处理。

```mermaid
graph TB
    A[测段<br/>同一时段采集] --> B1[本地测点A<br/>含本地噪声]
    A --> B2[本地测点B<br/>含本地噪声]
    A --> C[远参考站<br/>远场信号]
    
    B1 --> D[远参考处理]
    B2 --> D
    C --> D
    
    D --> E[阻抗估计<br/>噪声被有效压制]
    
    style C fill:#e8f5e9
    style D fill:#c8e6c9
    style E fill:#c8e6c9
```

**远参考处理的关键要求：**
- 同一测段内的所有测点必须在**时间上有重叠**
- 远参考站与本地测点之间噪声应**不相关**
- 建议每个测段包含至少1个远参考站

> 💡 **提示**：只有同属一个测段的测点之间才能进行远参考处理。不同测段的测点无法互相作为远参考站。

**测段设置建议：**
- 将同一时间段采集的测点放在同一测段
- 将远参考站单独建为一个测段
- 远参考站测段应与目标工区的测段时间段重叠

**📊 测段统计信息：**

| 属性 | 说明 |
|-----|------|
| Sites | 测点列表 |
| SiteCount | 测点数量（自动计算） |
| ProcessSchema | 关联的处理方案 |

### 批量加载测点

**从文件加载（通用）：**
1. 右键测段 → **Load Sites**
2. 选择一个或多个数据文件（支持多选）
3. 确认覆盖提示后，软件**清空测段内全部测点**并导入新测点
4. 若需保留已有测点，请用 **Load Sites (Append)**

**Phoenix 按目录批量加载：**
1. 右键测段 → **Load Dir Phoenix Sites**
2. 选择包含多个测点子文件夹的父目录
3. 每个**子文件夹 = 一个测点**（测点名取子文件夹名）；每个子文件夹内取第一个 `.tbl` 作为头文件

**从 EDI 加载：**
1. 右键测段 → **Load EDIs**（清空测段）或 **Append EDI Site**（追加）
2. 选择 `.edi` 文件（支持多选）

---

## 测点管理

### 测点属性

```mermaid
graph TB
    A[测点Site] --> B1[Name 名称]
    A --> B2[Owner 所有者]
    A --> C1[Longitude 经度]
    A --> C2[Latitude 纬度]
    A --> D1[BoxID 采集盒编号]
    A --> E1[MaxFrequency 最大频率]
    
    style A fill:#e3f2fd
    style B1 fill:#e8f5e9
    style C1 fill:#fff8e1
    style D1 fill:#f3e5f5
    style E1 fill:#e0f7fa
```

| 属性 | 说明 |
|-----|------|
| **📋 基本信息** | |
| Name | 测点名称 |
| Owner | 所有者 |
| Description | 描述 |
| Surveyor | 测量员 |
| DataCollector | 数据采集者 |
| DataProcessor | 数据处理者 |
| CreationTime | 创建时间 |
| DataQuality | Perfect / Good / Well / Qualified / Unqualified |
| **🌍 坐标信息** | |
| Longitude | 经度 |
| Latitude | 纬度 |
| Altitude | 高程 |
| **📦 采集盒信息** | |
| BoxID | 采集盒编号 |
| EPreamplifier | 电场前置放大器 |
| ExGroundRes | Ex接地电阻 |
| EyGroundRes | Ey接地电阻 |
| **📊 频率信息** | |
| MaxAvailableFrequency | 最大可用频率 |
| MinAvailableFrequency | 最小可用频率 |

### 测点操作

| 操作 | 菜单 |
|-----|------|
| 编辑属性 | **Edit Site** |
| 分量类型 | **EH Type**（E+H / E / H / Only Hz） |
| 数据质量 | **Data Quality** |
| 导出 EDI | **Export EDI** |

### 数据质量等级

| 等级 | 说明 |
|-----|------|
| Perfect | 优秀 |
| Good | 良好 |
| Well | 较好 |
| Qualified | 合格 |
| Unqualified | 不合格 |

### 测点排序

右键测段 → **Sort Sites**，按下列字段排序（每项含 **Positive** 升序 / **Reverse** 降序）：

| 子菜单 | 排序依据 |
|:---|:---|
| **By Latitude** | 纬度 |
| **By Longitude** | 经度 |
| **By Name** | 测点名称 |
| **By Begin Time** | 采集开始时间 |
| **By End Time** | 采集结束时间 |

排序后工程树中测点顺序会更新（不改变测点数据）。测段 **FFT Process → All Sites (Same Calibration)** 以排序后的**第一个测点**为标定模板，批量同标定 FFT 前可先调整顺序。

### 测段表格批量编辑

当同一测段内有大量测点需要统一修改坐标、传感器编号、电极长度或质量等级时，使用表格编辑比逐个 **Edit Site** 更高效。

**打开方式**：右键测段 → **Edit Site Table**（中文界面：**编辑测点表格**）

![测段表格编辑流程](../_static/images/site_table_edit.png)

**可编辑列：**

| 列名 | 说明 |
|:---|:---|
| Name | 测点名称（改名会同步重命名数据目录） |
| Longitude / Latitude / Altitude | 坐标与高程 |
| BoxID | 采集盒编号 |
| Hx / Hy / Hz | 磁传感器编号 |
| Ex Length / Ey Length | 电极距（米） |
| Begin Time / End Time | 采集起止时间 |
| Ex Angle | Ex 旋转角（度） |
| Quality | 数据质量等级 |

**常用操作：**

| 按钮 | 功能 |
|:---|:---|
| **Save** | 保存修改并写回测点；Phoenix 测点会同步更新 `.tbl` |
| **Reset** | 放弃修改，恢复打开时的数据 |
| **Export CSV** | 导出表格为 CSV，便于 Excel 编辑 |
| **Import CSV** | 从 CSV 批量导入（列名须与表格一致） |

> **提示**：批量改坐标后，可在 **ViewTab → Map** 检查空间分布；导出 KML 前确认经纬度已正确保存。

### 通道配置

每个测点包含5个电磁场通道，可独立配置：

```mermaid
graph TB
    E1[Ex X方向电场]
    E2[Ey Y方向电场]
    H1[Hx X方向磁场]
    H2[Hy Y方向磁场]
    H3[Hz Z方向磁场]
    
    style E1 fill:#e8f5e9
    style E2 fill:#e8f5e9
    style H1 fill:#e3f2fd
    style H2 fill:#e3f2fd
    style H3 fill:#e3f2fd
```

| 通道 | 索引 | 反向 | 长度(m) | 传感器 | 旋转角(°) |
|-----|------|------|--------|--------|----------|
| Ex | ✓ | ✓ | ✓ | - | ✓ |
| Ey | ✓ | ✓ | ✓ | - | ✓ |
| Hx | ✓ | ✓ | ✓ | ✓ | ✓ |
| Hy | ✓ | ✓ | ✓ | ✓ | ✓ |
| Hz | ✓ | ✓ | ✓ | ✓ | ✓ |

**配置项说明：**

| 配置项 | 说明 |
|-------|------|
| 索引 | 通道在数据文件中的顺序号 |
| 反向 | 是否翻转信号方向 |
| 长度 | 电场电极距离（仅Ex、Ey） |
| 传感器 | 磁传感器编号（仅Hx、Hy、Hz） |
| 旋转角 | 通道相对于地理北的旋转角度 |

### 时间信息

| 属性 | 说明 |
|-----|------|
| BeginTime | 采集开始时间 |
| EndTime | 采集结束时间 |
| ProcessBeginTime | 处理开始时间（可选） |
| ProcessEndTime | 处理结束时间（可选） |
| TimeLength | 采集时长（小时，自动计算） |

### 特殊功能

**🔄 拖放文件更新（Edit Site 对话框）**

在 **Edit Site** 属性窗口的文件列表区域，可将单个文件拖入以更新测点信息：

| 文件类型 | 更新内容 |
|---------|---------|
| .tbl | 自动更新Phoenix测点坐标、时间、采集盒ID、传感器ID、电极长度、旋转角 |
| .lemi | 更新LEMI通道索引 |
| .stfc | 加载傅里叶系数（`.STFC`） |

> 每次仅支持拖入**一个**文件；工程树本身不支持拖放导入。

**💾 自动备份**

| 操作 | 备份行为 |
|-----|---------|
| 修改Phoenix TBL | 自动备份为 .tbl.backup |
| 修改RMT JSON | 自动备份原文件 |
---

## 远参考站管理

### 远参考处理说明

```mermaid
graph TB
    A[本地测点] --> C[Edit Spectrum]
    B[远参考站 Set as Group Remote Site] --> C
    C --> D[勾选参考站 + Robust 估计]
    D --> E[Export EDI]
```

远参考处理用于消除本地噪声的影响，提高阻抗估计的准确性。**远参考处理在 Edit Spectrum 中完成**。

> 💡 **提示**：在**参考站**右键 **Set as Group Remote Site** 可对测段内其余测点**批量应用远参考预处理**（后台线程）；随后在 **Edit Spectrum** 中勾选远参考站并选择 Robust 估计方法做精细筛选。

**前置条件：**

| 条件 | 说明 |
|:---|:---|
| 同一测段 | 参考站与本地站须在**同一测段**；远参考站用 **Load Sites (Append)** 导入，勿用覆盖式 **Load Sites** |
| 参考站已有 FC | 参考站须先完成 **FFT Process**（存在 `.STFC`），否则批量预处理无法读取参考 FC |
| 时间重叠 | 参考站与本地站采集时段须有重叠，否则远参考估计无效 |
| 操作对象 | 在**参考站**（非本地站）右键 **Set as Group Remote Site**；会跳过参考站自身，对其余测点逐个后台处理 |

处理进度在 **ViewTab → Threads** 查看；完成后打开各本地测点 **Edit Spectrum** 勾选 **Available Remote Sites** 中的参考站。

### Edit Spectrum 中的远参考操作

1. 右键测点 → **Edit Spectrum**
2. 在左侧面板查看可用的远参考站列表
3. **勾选**要使用的远参考站
4. 选择参考方案（RE / RH / REH 等）
5. 应用 Robust 估计后查看视电阻率/相位曲线

### 远参考方案

| 方案 | 代码 | 说明 |
|------|------|------|
| 本地电场参考 | LE | 使用本地电场 Ex/Ey 作为参考 |
| 本地磁场参考 | LH | 使用本地磁场 Hx/Hy 作为参考 |
| 本地电磁场参考 | LEH | 本地电场+磁场组合，按相干性加权 |
| **远参考电场** | RE | 使用远参考站电场 Ex/Ey ⭐推荐 |
| **远参考磁场** | RH | 使用远参考站磁场 Hx/Hy ⭐推荐 |
| **远参考电磁场** | REH | 频率自适应切换：≥50Hz用远参考电场，<50Hz用远参考磁场 |
| 远E/本地H | RELH | 频率自适应切换：≥50Hz用远参考电场，<50Hz用本地磁场 |

> 💡 **推荐**：使用 RE（远参考电场）或 RH（远参考磁场）可获得最佳远参考效果。

> 📖 详细筛选与估计步骤见第五章、第六章。

---

## 坐标管理

### 从KML导入坐标

从 KML 文件批量更新测段内测点坐标：

1. 准备 KML 文件，Placemark 须为 **Point** 类型（含经纬度、高程）
2. 右键测段 → **Load KML Coordinate**
3. 选择 KML 文件；软件按名称匹配：**测点名须包含 Placemark 名称**（子串匹配，区分大小写取决于 KML 内容）

> 例：测点名 `ABC01`，KML Placemark 名 `ABC` 可匹配；反之 Placemark 名长于测点名则无法匹配。

### 写回 Phoenix TBL

在 MTDP 中修改测点坐标、传感器编号、电极长度等属性后，若需同步到原始 `.tbl` 文件：

1. 右键**工区** → **UpdateTBL**
2. 软件遍历工区内各测点，将当前属性写回对应 `.tbl`
3. 若 `.tbl.backup` 尚不存在，会先自动备份原文件

### E+H 分离测点（H 站合并）

电场与磁场分测时，测点可设为 **EH Type → E** 或 **H**，再通过 H 站 FC 合并：

| 操作 | 入口 | 说明 |
|:---|:---|:---|
| **Set H Site** | **E 测点**右键 | 对话框中从同测段列表选择对应 **H 测点**，合并 E/H 傅里叶系数；勾选 **More** 可设置 E、H 通道旋转角 |
| **Set as Group H Site** | **H 测点**右键 | 以当前 H 测点 FC 为源，**批量合并到测段内其余全部测点**（后台线程，可在 **Threads** 查看）；H 测点须已有 FC |
| **Update Site H** | 测段右键 | 从 `.txt` 批量配置（见下方格式） |

**Update Site H 文本格式**（UTF-8 或 ANSI 均可，空格/逗号/Tab 分隔）：

```
H测点名
E测点名1
E测点名2
E测点名3 45
```

- 第 1 行：H 测点名（须已在测段内且已有 FC）
- 第 2 行起：待合并的 E 测点名；行末可选旋转角（度），用于 Hx/Hy 通道校正
- 测段内找不到的测点名会被跳过

合并前各测点须已完成 **FFT Process**。

### 导出测点坐标与元数据

| 菜单 | 层级 | 输出 |
|-----|------|------|
| **Export Site Coor** | 工区 | 保存对话框指定路径；每行 `测点名 经度 纬度 高程`（空格分隔） |
| **Export Sites Info** | 测段或工区 | 自动写入该层级数据目录下的 `SitesInfo.dat`（逗号分隔元数据，字段说明见 [第 7 章](../chapters/chapter7.md#export-site-coor--export-sites-info)） |

### 坐标格式

MTDP支持以下坐标格式：
- 十进制度（推荐）
- 度分秒（自动转换）

---

## 工程文件管理

### 保存与备份

**手动保存：**
- **Project → Save Project**（Ctrl+S）
- **Project → Save Project To**（另存为）

**自动备份：**
- 每次 **Save Project** 时，当前 `{工程名}.MTDPE` 会轮转备份为 `{工程名}.MTDPE-yyyy-MM-dd-hh-mm-ss`
- 工程目录最多保留 **9 份**时间戳备份
- 编辑过程中另有一份 `{工程名}.AutoSave.MTDPE`（进入 Edit Spectrum 等操作时自动更新）
- **Project → Restore AutoSave** 弹出三选一：**是** = 加载 AutoSave 文件；**否** = 加载手动保存的 `.MTDPE`；**取消** = 不操作
- 备份文件位于工程目录下

### 工程信息存储

工程信息保存在以下位置：

- **工程文件列表**: `Configurations/ProjectInfos.XML`
- **语言文件**: `Configurations/Lang/` 目录

### 工区包（`.WA`）交换

在工程之间迁移单个工区时，使用 **Export WorkArea** / **Load WorkArea** 配对：

```mermaid
graph LR
    A[工区右键 Export WorkArea] --> B[.WA 文件]
    B --> C[工程右键 Load WorkArea]
    C --> D[工区追加到当前工程<br/>数据复制到工程目录]
```

| 操作 | 菜单位置 | 说明 |
|:---|:---|:---|
| 导出 | **工区**右键 → **Export WorkArea** | 保存为 `.WA` 文件（对话框指定路径） |
| 导入 | **工程**右键 → **Load WorkArea** | 选择 `.WA` 文件，数据复制进当前工程并弹出工区属性对话框 |

> **Export WorkArea** 仅在工区右键；**Load WorkArea** 仅在工程右键。

### 工程级导出

右键工程节点可使用：

| 菜单 | 说明 |
|-----|------|
| **Export EDI** / **Export EDI (Flat)** | 批量导出阻抗 EDI |
| **Export KML** | 导出测点地理分布 |
| **Load WorkArea** | 从 `.WA` 工区包导入工区（追加到当前工程） |

---

## 多语言支持

MTDP支持多语言界面：

1. 选择 **MTDP Setting → 语言/Language**
2. 选择语言：
   - 中文
   - English
3. 重启软件生效

语言文件存储在 `Configurations/Lang/` 目录。

---

## 常用操作快捷方式

| 操作 | 方法 |
|-----|------|
| 复制测点 | 测点右键 **Copy**（仅复制到内存缓冲区，须在同一工程会话内 **Paste Site**） |
| 粘贴测点 | 测段右键 **Paste Site** — 复制数据目录，测点名加 **`Copy` 后缀**，并弹出 **Edit Site** 属性对话框 |
| 粘贴整段测点 | 测段右键 **Copy Group** → 目标测段 **Paste Sites From Group** — 复制源测段**全部测点**（不含测段节点）；**保留原测点名**，重名时自动追加数字后缀；**不**弹出属性对话框 |
| 复制测段 | 测段右键 **Copy Group** → 目标工区 **Paste Group** — 新建测段 `{原名}Copy`、复制全部数据，并弹出 **Edit Group** 属性对话框 |
| 删除 | **Delete** 键或右键 **Delete**；按层级弹出确认（工区/测段/测点），确认后**连同磁盘数据目录一并删除**，**不可撤销** |
| 重命名 | **F2** 打开 **Edit Site** / **Edit Group** / **Edit WorkArea**；测点**单击**看曲线、**双击**打开属性 |
| 多选 | Ctrl+点击；Shift+点击范围选择 |
| 同级排序 | **Ctrl+Shift+↑/↓** 调整工区/测段/测点在树中的顺序 |
