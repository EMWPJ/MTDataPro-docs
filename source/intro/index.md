# 简介

欢迎来到 **MTDataPro** —— 大地电磁（MT）数据处理软件。

本手册面向**一线数据处理用户**，按「安装 → 导入 → 处理 → 导出」组织内容，帮助您快速上手并作为日常操作参考。

## 三步上手

| 步骤 | 文档 | 预计时间 |
|:---:|:---|:---:|
| 1 | [安装与授权](install) | 5 分钟 |
| 2 | [快速入门](quickstart) | 10 分钟 |
| 3 | [仪器数据导入](../chapters/chapter4) | 按需查阅 |

![典型处理流程](../_static/images/user_workflow.png)

## 手册结构

| 部分 | 章节 | 适合谁 |
|:---|:---|:---|
| 入门 | [安装](install) · [快速入门](quickstart) · [第 1 章](../chapters/chapter1) | 新用户 |
| 原理（可选） | [第 2 章](../chapters/chapter2) | 需了解 MT 基础者 |
| 实操 | [第 3–8 章](../chapters/chapter3) | 日常数据处理 |
| 参考 | [实例展示](../gallery/index) · [附录](../appendices/appendixA) | 查流程、快捷键、FAQ |

> 本手册**不包含**正演建模、合成时间序列、SSA/MSSA 等研发向功能。

## 什么是 MTDataPro？

MTDataPro（Magnetotelluric Data Processing）是一款专业的 MT 数据处理软件，用于大地电磁测深数据的处理和分析。

MTDataPro 是由 王培杰 开发和维护的大地电磁数据处理软件。该软件提供了从原始时间序列数据导入、处理、分析到结果导出的完整工作流程，支持多种主流 MT 仪器数据格式。

## 主要特点

- **多仪器支持**：Phoenix、Metronix、LEMI、ATTS、RMT 等主流仪器格式
- **完整处理流程**：时间序列预处理、FFT 频谱分析、传递函数估计
- **智能数据筛选**：自动质量评估、Robust 估计、参考道处理
- **可视化输出**：专业图表绘制、地理信息展示
- **标准格式导出**：EDI 等国际标准格式

## 版本信息

- **当前版本**：v1.9.5
- **运行平台**：Windows 64 位

## 系统要求

- **操作系统**：Windows 10/11 64 位
- **内存**：建议 16 GB RAM（最低 8 GB）
- **硬盘**：2 GB 可用空间
- **显示器**：1920×1080 或更高分辨率

## 快速链接

| 快速入门 | 安装指南 | 处理流程 |
|:---:|:---:|:---:|
| [10 分钟完成第一次数据处理](quickstart) | [安装、配置与授权](install) | [时间序列处理详解](../chapters/chapter5) |

| 仪器支持 | 数据导出 | 常见问题 |
|:---:|:---:|:---:|
| [Phoenix、Metronix、LEMI](../chapters/chapter4) | [EDI 格式](../chapters/chapter7) | [FAQ 与故障排除](../appendices/appendixD) |

## 文档下载

- [MTDataPro 中文手册源码](https://github.com/EMWPJ/MTDataPro-docs)
- [MTDataPro 中文手册 PDF](https://github.com/EMWPJ/MTDataPro-docs/releases)（即将提供）

## 外部链接

- [MTDataPro 文档仓库](https://github.com/EMWPJ/MTDataPro-docs)
- [参与讨论](https://github.com/EMWPJ/MTDataPro-docs/discussions)

## 引用 MTDataPro

如果您在科研工作中使用了 MTDataPro，请引用：

```bibtex
@software{mtdp2026,
  title = {MTDataPro: A Professional Magnetotelluric Data Processing Software},
  author = {王培杰},
  year = {2026},
  version = {1.9.5},
  url = {https://github.com/EMWPJ/MTDataPro-docs}
}
```

## 联系方式

- **技术支持**：wangpj@yangtzeu.edu.cn
- **商务合作**：xufjyu_edu@163.com
- **Issue 反馈**：[GitHub Issues](https://github.com/EMWPJ/MTDataPro-docs/issues)
