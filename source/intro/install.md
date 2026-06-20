# 安装

MTDataPro 是免安装软件，无需运行安装程序。下载压缩包后解压即可使用。

## 下载软件

从以下渠道获取 MTDataPro：

- **官方发布**：联系开发团队获取最新版本
- **版本更新**：关注更新通知获取新版本

## 解压软件

1. 下载 MTDataPro 压缩包（ZIP格式）
2. 解压到目标目录（如 `D:\Software\MTDataPro` 或 `C:\MTDataPro`）
3. 确保目录路径不包含中文字符或特殊符号

## 目录结构

解压后的目录结构如下：

```
MTDataPro/
├── MTDP0001V.exe ~ MTDP0050V.exe  # V版本主程序（便携版，50个）
├── MTDP0001.exe, MTDP0003.exe,    # 注册版本主程序（需硬件绑定）
│    MTDP0103.exe, MTDP1046.exe
├── *.dll              # 运行时库（Torch、MKL、TBB、FFTW等）
├── CalibrationFiles/  # 标定文件目录
├── Configurations/    # 配置文件目录
├── tmp/               # 临时文件目录
├── Manual/            # 说明文档（HTML和PDF格式）
├── protected/         # 保护目录（存储便携版备份副本）
├── license.lic        # 公共许可文件
└── ReleaseInfo.txt    # 发布信息
```

### 目录说明

| 目录/文件 | 说明 |
|----------|------|
| `MTDP0001V.exe ~ MTDP0050V.exe` | V版本（便携版），即插即用，无需注册，共50个 |
| `MTDP0001.exe, MTDP0003.exe, MTDP0103.exe, MTDP1046.exe` | 注册版本，需绑定电脑硬件 |
| `CalibrationFiles/` | 仪器标定文件 |
| `Configurations/` | 用户配置文件 |
| `tmp/` | 临时工作目录 |
| `Manual/` | 软件说明书（HTML/PDF） |
| `protected/` | 便携版备份副本存储目录，用于安全恢复 |

## 软件启动

### V版本（便携版）

双击 `MTDPxxxxV.exe` 即可直接运行，无需注册授权。

### 注册版本

首次运行注册版本需要激活：

1. 将 `MTDPxxxx.exe` 与同目录下的 `MTDPxxxx.lic`（或 `license.lic`）放在同一文件夹
2. 双击 `MTDPxxxx.exe` 启动 MTDataPro
3. 若提示授权，按对话框说明输入序列号或确认硬件绑定

序列号与电脑硬件绑定，每个序列号只能在授权的电脑上使用。

## 首次配置

首次运行建议完成以下设置（**MTDP Setting** 菜单）：

| 设置项 | 菜单 | 说明 |
|:---|:---|:---|
| 标定路径 | **Box Calibration Dir** / **Sensor Calibration Dir** | CLB/CLC 标定文件目录 |
| 多路径管理 | **Manage Calibration Paths** | 添加多个标定搜索路径 |
| 临时目录 | **Tempory File Path** | 处理临时文件（可用发布包内 `tmp/`） |
| 并行线程 | **Max Threads** | 建议设为 CPU 核心数 |

新建工程时在对话框中指定**工程目录**与**数据目录**即可。

### 选择界面语言

1. 选择 **MTDP Setting → 语言/Language**
2. 选择 **Chinese** 或 **English**
3. 重启软件后生效

## 外部依赖

MTDataPro 依赖以下外部库（已包含在压缩包中）：

| 依赖 | 用途 |
|------|------|
| Intel MKL / FFTW | 数学运算与 FFT |
| 其他 DLL | 仪器通信、图形界面等运行时库（已随包提供） |

## 常见问题

### 无法启动

- 检查是否缺少运行库（VC++ Redistributable）
- 确保解压路径不包含中文字符
- 查看日志文件获取错误信息

### 注册失败

- 检查序列号是否正确输入
- 确认是在授权的电脑上使用
- 联系技术支持获取帮助

## 软件更新

1. 下载新版本压缩包
2. 关闭正在运行的 MTDataPro
3. 解压到原安装目录，覆盖旧文件
4. 原有的工程文件和授权通常可以继续使用
