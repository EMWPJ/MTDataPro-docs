{.unnumbered}
# 贡献指南

感谢您对 MTDataPro 文档的关注与支持！手册源码托管在 [MTDataPro-docs](https://github.com/EMWPJ/MTDataPro-docs)，欢迎反馈问题或直接修改。

## 如何贡献

1. **发现问题**：浏览 [Issue 列表](https://github.com/EMWPJ/MTDataPro-docs/issues) 或报告新问题
2. **Fork 仓库**：创建您自己的副本
3. **进行修改**：编辑 Markdown 源文件
4. **本地预览**：构建文档验证修改
5. **提交 Pull Request**：您的修改将被审核并合并

## 文档结构

```
docs-site/
├── source/
│   ├── conf.py           # Sphinx 配置
│   ├── index.md          # 首页
│   ├── intro/            # 简介、安装、快速入门
│   ├── chapters/         # 第 1~8 章 (chapter1-8)
│   ├── appendices/       # 附录 A~G (appendixA-G)，G 是术语表
│   ├── tutorial/         # Python 绘图教程
│   ├── gallery/          # 实例展示
│   └── _static/images/   # 图片（shots/ 为软件真实截图）
├── scripts/              # 截图工具(capture/)、链接检查等
└── pdf_output/           # 生成的 PDF
```

## 本地构建

```bash
# 安装依赖
pip install -r requirements.txt

# 构建网页版
sphinx-build -b html source _build/html

# 检查站内链接、锚点和图片引用
python -I scripts/checklinks.py
python -I scripts/capture/checkrefs.py
```

## 写作规范

**写什么**

- 面向使用者：讲清楚在哪一步做什么、容易错在哪，不写软件内部实现
- 同一件事只讲一处，别处用链接指过去；查阅性内容（菜单清单、文件格式、术语解释）放附录
- 详略得当：主线（导入 → FFT → 精细处理 → 导出）写足，原理和进阶内容点到为止
- 软件不设合格标准：不把相干度、相位、误差棒的数值写成“合格 / 不合格”的界线，判断曲线以整体形态表述
- 未成熟或已隐藏的功能不写（SSA、SAMD、TDN、ATTS 自动降采样）；授权与加密的实现细节不写

**怎么称呼**

- 工程树的第三级统一叫**分组**（不叫“测段”）
- 菜单名先写英文界面的写法，括号里附中文界面的写法；对照表在软件的 `Configurations/Lang/zh.json`
- 软件里的按钮、页签按界面上的实际文字写，改界面相关内容前先核对截图或窗体文件

**怎么写**

- 操作步骤配软件截图；截图用 `scripts/capture/` 工具采集（见其 README），不手工拼图
- 每章开头用“本章要点”框（`admonition` + `class: keypoints`）列出本章要做的事和易错点
- 注意、提示用提示框（`admonition`），不要用引用块或冒号围栏
- 关键步骤写一句“你会看到”，让读者知道操作成功的样子
- 不用表情符号；标题不带“（简要）”之类的修饰；更新日志式的措辞（“已升级”“不再…”）只出现在附录 E
- 不把“失败时会提示错误”“路径复制到剪贴板”这类软件的自然表现写进步骤
- 正文里不出现源码中的函数名、属性名和内部变量名
- 表格单元格控制在一两句话以内，放不下的内容拆成列表或正文
- 公式使用 LaTeX 格式，流程图使用 Mermaid

**图**

- 一张图只讲一件事：讲清一个流程、一种结构或一个原理。紧挨着的表格或步骤已经说清楚的内容，不再画图重复；反过来，图里已有的内容也不必再用表格复述。
- 画图之前先对照当前版本的界面和代码核对内容：菜单名、按钮名用界面上的原文；软件改了界面，相关的图要跟着重画。
- 流程图（Mermaid）：
  - 一条线走完的步骤（不超过五步）用从左到右（`flowchart LR`）；有分支、判断或循环的用从上到下（`flowchart TD`）。图的自然宽度控制在 1000 像素以内（网页正文的宽度），再宽的话 PDF 里字会太小。
  - 节点里只写短语；需要补充说明时另起一行小字：`<br/><small>说明</small>`。标签里有括号、引号等符号时整个标签用双引号包起来。
  - 用节点类区分角色，一张图里 `key` 不超过两个：`start`（起点）、`key`（关键步骤、推荐做法）、`decide`（判断）、`result`（结果）、`warn`（注意、会清空数据）、`sub`（次要）。写法是图末的 `class A start`。
  - 字体、配色、箭头样式都在 `source/mermaid-config.json` 里，网页和 PDF 共用这一份；图里不要再写 `style` 或 `classDef`。
  - 分组框（`subgraph`）的标题和里面的第一个节点挨得很近，不要改配置里的 `flowchart.padding`；左右并排的两个分组框会被拉宽，需要上下排时在两个分组框之间加一条不可见连线（`T1 ~~~ T2`）。
- 文字讲了几段还没讲清的内容——哪个量对应哪个量、数据在某一步变成了什么、几个选项各是什么意思——优先补一张示意图，不要再加表格
- 原理示意图和概念示意图用 `scripts/figures/` 下的 `make_figures.py`（第 2 章原理图）和 `make_concept_figures.py`（第 2、3、5、6 章的概念图）生成，同时输出 SVG（网页）和 PDF（LaTeX），页面里用 ```` ```{figure} …/名字.* ```` 引用并写图注。图注要说明它是示意还是实测；模拟出来的曲线不能写成实测数据。
- 截图、流程图、示意图都要在网页和 PDF 里各看一遍：截图用 `scripts/capture/` 的工具；流程图可以用 mermaid-cli 单独渲染成图片检查（`mmdc -c source/mermaid-config.json -i 图.mmd -o 图.png`）。

## 注意事项

- 提交前请确保文档可以正常构建，且 `checklinks.py` 与 `checkrefs.py` 没有报错
- 图片使用相对路径引用
- 代码块请指定语言以获得语法高亮
