{.unnumbered}
# 附录 C：文件格式速查

本附录按扩展名列出使用过程中会遇到的文件：是什么、放在哪里、与哪个菜单有关。各仪器原始数据格式由厂商定义，本手册不展开。

## 按扩展名查找

| 扩展名 | 是什么 | 在哪里 | 相关菜单 |
|:---|:---|:---|:---|
| `.MTDPE` | 工程主文件 | 工程目录 | Project → New / Open / Save Project |
| `.MTDPE-yyyy-MM-dd-hh-mm-ss` | 工程的轮转备份，保留最近 10 份 | 工程目录 | Save Project 时自动生成 |
| `.AutoSave.MTDPE` | AutoSave 中间稿 | 工程目录 | Restore AutoSave |
| `.WA` | 工区包，用于在工程之间迁移工区 | 导出时指定 | Export WorkArea / Load WorkArea |
| `.XMLTSPS` | 处理方案预设 | 程序目录的 `Configurations\` | 处理方案对话框的预设栏 |
| `.TBL` | Phoenix 测点的表文件，记录坐标、通道、采集参数等 | 测点数据目录 | Load Sites；Edit Site |
| `.TS3` 等 `.TSn` | Phoenix 时间序列数据，按频段分文件 | 测点数据目录 | Load Sites；Time Series Viewer |
| `.mxsite`、`.ats`、`.atm` | Metronix 测点索引、时间序列 | 数据目录 | Load Sites |
| `.lemi`、`.lemijson`、`.mat` | LEMI 数据 | 数据目录 | Load Sites |
| `.sbf`、`.tr1`～`.tr3`、`.rmtjson` | RMT / CASRMT 数据 | 数据目录 | Load Sites；Load SBF Group |
| `.atts`、`.atinfo` | ATTS 数据 | 数据目录 | Load Sites |
| `.STFC` | 傅里叶系数（FC） | 测点数据目录 | FFT Process 生成；Load FC 导入 |
| `.STFCG` | 处理版本文件，每个处理版本一个 | 测点数据目录 | Edit Spectrum |
| `.clb`、`.clc` | 采集盒、磁传感器的标定文件 | 标定目录 | Manage Calibration Paths；Calibration Viewer |
| `.CAL` | 分组互标定得到的磁棒标定 | 程序目录的 `CalibrationFiles/RMT/` | Group Inter Calibration |
| `.EDI`、`.PLT` | 导出的结果文件 | 导出时指定 | Export EDI / Load EDIs |
| `.kml`、`.kmz` | 测点的地理分布 | 导出时指定 | Export KML / KMZ |
| `.dat` | 文本数据，内容见下表 | 数据目录或导出位置 | Export Paint Data 等 |
| `.html` | HTML 测点报告 | 导出时指定 | Export HTML Report |

## `.dat` 文件

| 文件 | 内容 | 由哪个菜单生成 |
|:---|:---|:---|
| `{测点名}-{参数名}.dat` | 测点各参数随频率的变化。首行是 `#Fre 参数名`，之后每行“频率 + 数值” | Export Paint Data（测点） |
| `{分组名}-Paint.dat` | 分组的汇总数据 | Export Paint Data（分组） |
| `{频率}-PhaseTensor.dat` | 各频点的相位张量 | Export Paint Data（分组） |
| `{分组名}-Coor.dat` | 分组里测点的坐标 | Export Paint Data（分组） |
| `SitesInfo.dat` | 测点信息汇总，每行一个测点 | Export Sites Info |
| `{分组名}-DataQuality.dat` | 各测点的数据质量等级 | Export Data Quality |
| `{测点名}-Rhoplus.dat`、`{测点名}-Predict.dat` | 一维反演响应曲线（文件名沿用旧名，算法默认 ARIA）、AI 重构的四个分量曲线 | Export RhoPlus Predict |

## EDI 文件的段结构

EDI（Electrical Data Interchange）是 MT 数据的标准交换格式，可以用文本编辑器打开。MTDataPro 导出的 Impedance EDI 由下面这些段组成：

```text
>HEAD
DATAID=...
FILEBY="MTDP"
PROGVERS="MTDP Ver <版本号>"
...
>INFO
（说明文字：磁偏角、REMOTEREF 等）
>=DEFINEMEAS
...
>MTSECT
SECTID=站名
>FREQ
...
>ZROT ROT=ZROT
...
>ZXX.VAR ROT=ZROT
...
>END
```

| 段 | 内容 |
|:---|:---|
| **HEAD** | 头信息：数据标识、生成程序、测点坐标等 |
| **INFO** | 说明文字：磁偏角；用了远参考时写入 **REMOTEREF**（远参考站名及其坐标） |
| **=DEFINEMEAS** | 测量定义（测点方位、电极距等） |
| **MTSECT** | 测量段标识（EDI 标准里的 MT section），`SECTID=` 后面是测点名 |
| **FREQ** | 频率列表（Hz） |
| **ZXX / ZXY / ZYX / ZYY** | 阻抗各分量，段内每个频率一行 |
| **ZXX.VAR / ZXY.VAR / ZYX.VAR / ZYY.VAR** | 阻抗各分量的方差，行与阻抗段一一对应 |
| **END** | 文件结束 |

```{admonition} 导出后自查
:class: tip
用文本编辑器打开 EDI，确认三件事：HEAD 里的坐标是对的；FREQ 段的频率个数与阻抗段的行数一致；坐标不对时回到测点属性（Edit Site）里修改后重新导出。
```

## 标定文件

| 类型 | 内容 |
|:---|:---|
| **CLB**（电场盒标定） | 采集盒各频率点的幅值响应和相位响应 |
| **CLC**（磁传感器标定） | 磁传感器各频率点的复数响应，按传感器序列号对应 |

标定文件可以是文本格式（频率、幅值、相位，或频率、实部、虚部），也可以是 CSV 格式（`_CLB.csv`、`_CLC.csv`）。软件查找标定文件的顺序见[第 4 章 · 标定文件查找机制](../chapters/chapter4.md#标定文件查找机制)。

## 处理方案文件

处理方案保存为 `.XMLTSPS` 文件，内容包括频段、各子方案的窗函数和 FFT 参数、频率表、估计参数和自动筛选设置。在处理方案对话框里用**保存**导出、用**打开**导入，见[第 5 章](../chapters/chapter5.md)。
