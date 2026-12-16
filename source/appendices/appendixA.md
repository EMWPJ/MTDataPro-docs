{.unnumbered}
# 附录 A：快捷键与菜单速查

本附录供查阅：常用快捷键，以及工程、工区、分组、测点四个层级右键菜单的全部菜单项。菜单名先写英文界面的写法，括号里是中文界面的写法；各菜单的具体操作见第 3～7 章。

## 快捷键

### 工程管理

| 快捷键 | 功能 |
|:---|:---|
| Ctrl+N | **Project → New Project**（新建项目） |
| Ctrl+O | **Project → Open Project**（打开项目） |
| Ctrl+R | **Project → ReOpen Project**（重新打开项目） |
| Ctrl+S | **Project → Save Project**（保存项目） |
| Alt+F4 | **Project → Exit**（退出） |

### 工程树

| 快捷键 | 功能 |
|:---|:---|
| ↑ / ↓ | 在工程树里上下移动 |
| F2 | 打开选中节点的属性对话框 |
| Ctrl+Shift+N | 新建子项：工程 → 工区、工区 → 分组、分组 → 测点 |
| Ctrl+Shift+↑ / ↓ | 把选中的工区、分组或测点上移 / 下移 |
| Ctrl+Shift+D | 复制当前测点所在分组的处理方案 |
| Ctrl+D | 把复制的处理方案粘贴到当前测点所在的分组 |
| Ctrl+2 | 打开**轴范围**对话框 |
| Delete | 删除选中的测点、分组或工区 |

```{admonition} 注意：Delete 会删除数据
:class: warning
删除测点、分组或工区时，它们在工程数据目录下的文件夹会一并删除，而且**不能撤销**。按 Delete 之前确认没有选错节点，重要工程先 **Ctrl+S** 保存。
```

### 数据质量

选中测点后按住 **Alt**：

| 快捷键 | 功能 |
|:---|:---|
| Alt+1 ～ Alt+5 | 设为 完美 / 良好 / 一般 / 合格 / 不合格 |
| Alt+↑ 或 Alt+→ | 等级调好一级 |
| Alt+↓ 或 Alt+← | 等级调差一级 |

### 图表

| 快捷键 | 功能 |
|:---|:---|
| Ctrl（按下） | 开启 / 关闭图表平移模式 |
| Ctrl+Z / Ctrl+Y | 撤销 / 重做上一步选择（仅在图表选择模式下） |
| ← / → | 在椭圆显示模式下切换椭圆选择 |
| Enter 或空格 | 确认当前选择 |
| Backspace | 清除当前的多边形选择 |

## 顶栏菜单里常用的项

| 英文界面 | 中文界面 | 用途 |
|:---|:---|:---|
| **Project Setting → Process Schema** | 项目设置 → 处理方案 | 处理方案（FFT 参数） |
| **MTDP Setting → Manage Calibration Paths** | MTDP设置 → 管理标定路径 | 标定文件的搜索目录 |
| **MTDP Setting → Max Threads** | MTDP设置 → 最大线程数 | 后台线程数 |
| **MTDP Setting → 地图图层设置** | 同左 | 地图底图与图层 |
| **Tools → Time Series Viewer** | 工具 → 时间序列查看器 | 看原始波形 |
| **Tools → Calibration Viewer** | 工具 → 标定查看器 | 看标定曲线 |
| **Tools → Multi-Site Curve Comparison** | 工具 → 多测点曲线对比 | 多测点曲线叠放对比 |
| **Tools → Batch Plot...** | 工具 → 批量成图 | 批量出图 |
| **TS Process → MTU Downsample** | 时间序列处理 → MTU降采样 | 降采样、工频滤波 |
| **Project → Restore AutoSave** | 项目 → 恢复自动保存 | 恢复到 AutoSave 或手动保存的状态 |

## 右键菜单速查

右键菜单按选中的对象类型显示，共四个层级：**工程**、**工区**、**分组**和**测点**。界面概览见[第 1 章](../chapters/chapter1.md)。

### 工程右键菜单

| 菜单 | 说明 |
|:---|:---|
| **New WorkArea**（新建工区） | 新建工区 |
| **Load WorkArea**（加载工区） | 从 `.WA` 工区包导入工区，数据复制到当前工程目录 |
| **Expand All** / **Collapse All** | 展开 / 折叠工程树 |
| **Show Check Box**（显示复选框） | 在工程树里显示勾选框，用来勾选测点做批量操作（见[第 3 章](../chapters/chapter3.md#勾选与批量操作)） |
| **FFT Process All** | 工程内全部测点做 FFT |
| **Export EDI** / **Export EDI (Flat)** | 批量导出 EDI |
| **Export KML**（导出KML） | 导出测点的地理分布 |
| **Update**（更新） | 从磁盘重新加载工程树 |

### 工区右键菜单

| 菜单 | 说明 |
|:---|:---|
| **New Group**（新建分组） | 新建分组 |
| **Edit WorkArea**（编辑工区） / **Delete WorkArea**（删除工区） / **Copy WorkArea**（复制工区） | 工区的编辑、删除、复制 |
| **Export WorkArea**（导出工区） | 把工区导出为 `.WA` 包，与 **Load WorkArea** 配对使用 |
| **Paste Group**（粘贴分组） | 粘贴已复制的分组 |
| **Load Groups (Phoenix)** | 按目录批量重建分组，**会清空工区现有分组**：一级子文件夹是分组，其中的 `.tbl` 是测点 |
| **Load New Groups**（加载新组） | 同上，区别是二级子文件夹才是测点 |
| **Load SBF Group** | 批量加载 RMT / SBF 分组 |
| **FFT Process** | 工区内全部测点做 FFT |
| **Phoenix TsToFt** | Phoenix 时序转傅里叶系数 |
| **Export EDI**（导出 EDI） | 批量导出阻抗 EDI |
| **Export Paint Data**（导出绘图数据） | 导出绘图用的参数数据 |
| **Export Sites Info** / **Export Site Coor** | 测点信息 / 测点坐标 |
| **Export Project**（导出项目） | 把当前工区导出成一个独立的工程 |
| **Export KMZ** / **Export Omap KML** / **Export Normal KML** | 地理信息导出 |
| **UpdateTBL**（更新TBL） | 把测点属性（坐标、传感器、电极长度等）写回 Phoenix 的 `.tbl` |

### 分组右键菜单

分组右键是日常批量操作的主要入口。

**导入测点**

| 菜单 | 说明 |
|:---|:---|
| **Load Sites**（加载测点） | 导入测点，**会清空分组里已有的测点** |
| **Load Sites (Append)**（加载测点 (追加)） | 追加导入，保留已有测点 |
| **Load EDIs**（加载 EDI） / **Append EDI Site**（追加EDI测点） | 从 EDI 导入；前者清空分组，后者追加 |
| **Load Dir Phoenix Sites** | 按子目录批量导入 Phoenix，子文件夹名就是测点名 |
| **Load Multiple Files Site** / **(Append)**（加载多个文件测点） | 多个文件合并成一个测点 |
| **Batch Import MTU (Recursive)**（批量导入 MTU (递归)） | 递归查找 `recmeta.json`，导入 MTU-5C / 8A |
| **Load KML Coordinates**（加载KML坐标） | 从 KML 导入测点坐标 |
| **Paste Sites**（粘贴测点） | 粘贴已复制的测点 |

**批量整理**

| 菜单 | 说明 |
|:---|:---|
| **Rename Sites → Add Prefix** / **Add Suffix** | 批量给测点名加前缀 / 后缀 |
| **Sort Sites**（测点排序） | 按纬度、经度、名称、起止时间排序 |
| **Set Channels As First** | 以第一个测点为模板，统一各测点的通道序号 |
| **Set E Length As First** | 统一电极长度 |
| **Set Rotate As First** | 统一旋转角 |
| **Edit Site Table**（编辑测点表格） | 用表格批量编辑测点属性 |
| **Import Sites Distant For Paint**（导入测点距离） | 导入各测点到参考点的距离，供绘图使用 |

**处理**

| 菜单 | 说明 |
|:---|:---|
| **FFT Process**（FFT 处理） | 子菜单 **All Sites**（全部测点）/ **Left**（剩余测点）/ **All Sites (Same Calibration)**（全部测点 (同标定)），见[第 5 章](../chapters/chapter5.md) |
| **Group Inter Calibration**（分组互标定） | 用分组内两个测点的阻抗曲线反推磁棒标定 |
| **Phoenix TsToFt** / **Phoenix Robust Process** | Phoenix 专用的转换和稳健处理 |

**导出与管理**

| 菜单 | 说明 |
|:---|:---|
| **Export EDIs**（导出EDI） | Impedance / Spectrum / MTpy Format / PLT；批量导出时按数据质量等级筛选 |
| **Export Paint Data**（导出绘图数据） | 绘图用的参数数据 |
| **Export KMZ** / **Export Normal KML** / **Export Omap KML** | 地理信息导出 |
| **Export Sites Info** / **Export Data Quality** | 测点信息 / 数据质量汇总 |
| **Edit Group**（编辑分组） / **Delete Group**（删除分组） / **Copy Group**（复制分组） | 分组的管理 |
| **Append To Map**（追加到地图） | 把分组的测点追加到当前地图上 |

### 测点右键菜单

**管理与编辑**

| 菜单 | 说明 |
|:---|:---|
| **Edit Site**（编辑 测点） | 编辑测点属性（名称、坐标、通道等） |
| **Copy**（复制） / **Delete**（删除） | 复制或删除测点 |
| **Set Process Status**（设置处理状态） | 切换“已处理 / 未处理”标记 |
| **Rotate Restore**（旋转恢复） | 按各通道的旋转角度把数据转正 |
| **Set H Site**（设置磁道测点） | 为 E + H 分离观测的测点指定 H 站 |
| **EH Type**（EH 类型） | 测点的分量类型：E+H / E / H / Hz Only（只测了竖向磁道 Hz） |

**处理**

| 菜单 | 说明 |
|:---|:---|
| **FFT Process**（FFT 处理） | 单个测点做 FFT |
| **Edit Spectrum**（精细处理） | 打开精细处理窗口：筛选、清洗加权、估计 |
| **Load FC**（加载傅里叶系数） | 导入已有的 `.STFC` 文件，跳过 FFT |
| **Batch Remote Reference**（远参考站批量处理） | 以当前测点为参考站，给分组里的其他测点登记远参考 |

**数据质量与导出**

| 菜单 | 说明 |
|:---|:---|
| **Data Quality**（数据质量） | Perfect（完美）/ Good（良好）/ Fair（一般）/ Pass（合格）/ Fail（不合格） |
| **Export EDI**（导出 EDI） | Impedance / Spectrum / MTpy Format / PLT |
| **Export Paint Data**（导出绘图数据） | 绘图用的参数数据 |
| **Export GMT TS** | GMT 格式的时间序列 |
| **Export HTML**（导出 HTML） | 曲线的 HTML 预览 |
| **Export RhoPlus Predict**（导出 RhoPlus 预测） | 导出一维反演响应曲线（`-Rhoplus.dat`，算法默认 ARIA）和 AI 重构结果（`-Predict.dat`） |
