# 实例展示

本章节展示 MTDataPro 的典型数据处理场景，帮助您将操作步骤与预期结果对应起来。

## 典型工作流

```mermaid
graph LR
    subgraph 野外数据
        P[Phoenix .tbl] 
        M[Metronix .mxsite]
        L[LEMI .lemi]
    end
    subgraph MTDataPro
        I[Load Sites 导入] --> F[FFT Process]
        F --> S[频谱筛选]
        S --> E[Export EDI]
    end
    subgraph 后续分析
        E --> R[反演软件]
        E --> PY[Python / MTpy 绘图]
    end
    
    P --> I
    M --> I
    L --> I
```

## 场景一：Phoenix 宽频数据处理

**适用数据**：MTU-5/5A，`.tbl` + `.ts` 文件

| 步骤 | 操作 | 检查点 |
|:---:|:---|:---|
| 1 | 新建工程，创建工区与测段 | 工程树结构完整 |
| 2 | **Load Dir Phoenix Sites** 或 **Load Sites** | 测点数量与野外一致 |
| 3 | **Tools → Time Series Viewer**，检查波形 | 五通道齐全、无明显断点 |
| 4 | 配置 Process Schema，执行 **FFT Process** | 线程选项卡显示完成 |
| 5 | **Edit Spectrum** 筛选，**Save All**，右键 **Export EDI → Impedance** | EDI 可在反演软件中打开 |

## 场景二：远参考道处理

**适用场景**：测区附近存在参考站，需压制相干噪声

```mermaid
sequenceDiagram
    participant 本地站
    participant 参考站
    participant MTDataPro
    本地站->>MTDataPro: Load Sites 导入
    参考站->>MTDataPro: Load Sites Append 追加
    MTDataPro->>MTDataPro: 参考站右键 Set as Group Remote Site（批量预处理）
    MTDataPro->>MTDataPro: Edit Spectrum 勾选远参考 + Robust 估计
    MTDataPro->>MTDataPro: Export EDI
```

## 场景三：批量导出与质检

1. 测段右键 **FFT Process → All Sites** 批量计算（工区层级请直接用 **FFT Process**，无 All Sites 子菜单）
2. 逐站检查相干度（建议 > 0.7）
3. 工区右键 **Export EDI** 一次性导出
4. 使用 [Python 绘图教程](tutorial/plotting) 批量检查曲线

## 视电阻率曲线示意

```
ρ_xy (Ω·m)          φ_xy (°)
    |                  |
100 ┤    ○           45┤      ○
    |   /               |     /
 10 ┤  ○              0┤    ○
    | /                 |   /
  1 ┤○               -45┤  ○
    |_________________   |_________________
      10    100  1000      10    100  1000
           T (s)                  T (s)
```

## 地图视图

- 切换到 **ViewTab → Map** 自动加载**工程内全部测点**
- 工区/测段右键可导出 **KML / KMZ / Omap KML**，在 Google Earth 或 QGIS 中查看

## 更多案例

若您有典型处理流程希望纳入手册，可在 [GitHub Discussions](https://github.com/EMWPJ/MTDataPro-docs/discussions) 中分享。
