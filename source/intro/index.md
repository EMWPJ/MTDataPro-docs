{.unnumbered}
# 简介

欢迎来到 **MTDataPro** —— 大地电磁（MT）数据处理软件。本手册面向一线数据处理人员，按「安装 → 导入 → 处理 → 导出」组织内容，帮助您快速上手，并作为日常操作参考。

第一次使用，请直接从 [快速入门](quickstart) 开始，约 10 分钟即可完成第一次处理。

## 什么是 MTDataPro？

MTDataPro（Magnetotelluric Data Processing）用于大地电磁测深数据的处理和分析：从原始时间序列导入、FFT 频谱计算、传递函数（阻抗、倾子）估计，到 EDI 等标准格式导出，整套流程在一个软件里完成。

## 主要特点

- **多仪器支持**：Phoenix MTU-5/5A/5C/8A、Metronix ADU-06/ADU-07、LEMI 长周期仪器、国科 UltraEM Z5/Z5L/Z5-8C 系列（[www.igeoco.com](http://www.igeoco.com)）、RMT/CASRMT、Aether（ATTS）等格式，EDI 导入导出
- **稳健的筛选与估计**：Robust 稳健估计、远参考处理、多目标遗传算法筛选、马氏距离异常检测、AI 参考曲线
- **配套工具**：完整标定系统、工频滤波、降采样、批量处理、时间序列与标定文件格式转换
- **可视化与输出**：曲线图表、地图视图、EDI / PLT / MTpy 等格式导出

## 引用 MTDataPro

如果您在科研工作中使用了 MTDataPro，请引用：

```bibtex
@software{mtdp2026,
  title = {MTDataPro: A Professional Magnetotelluric Data Processing Software},
  author = {王培杰},
  year = {2026},
  version = {1.9.8.15},
  url = {https://github.com/EMWPJ/MTDataPro-docs}
}
```

## 联系方式

- **技术支持**：wangpj@yangtzeu.edu.cn
- **商务合作**：xufjyu_edu@163.com
- **问题反馈**：[GitHub Issues](https://github.com/EMWPJ/MTDataPro-docs/issues)
- **文档仓库**：[MTDataPro 中文手册源码](https://github.com/EMWPJ/MTDataPro-docs)；[下载 PDF 版](https://emwpj.github.io/MTDataPro-docs/mtdatapro.pdf)

寻求技术支持时，请一并提供：软件版本号（**Help → 关于** 中查看）、问题描述与复现步骤、必要的数据文件和系统配置信息。
