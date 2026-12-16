# MTDataPro Documentation

中文文档站点 for MTDataPro 大地电磁数据处理软件。

Built with [Sphinx](https://www.sphinx-doc.org/) and [myst-parser](https://myst-parser.readthedocs.io/).

## 在线文档

[在线手册](https://emwpj.github.io/MTDataPro-docs/) · [下载 PDF](https://emwpj.github.io/MTDataPro-docs/mtdatapro.pdf) · [更新日志](https://emwpj.github.io/MTDataPro-docs/appendices/appendixE.html)

## 快速开始

```bash
pip install -r requirements.txt
sphinx-build -b html source _build/html
```

删除或改名过页面时，先清空 `_build/html` 再构建，否则旧页面会留在输出目录里。

构建后检查站内链接、锚点和图片引用（调整过章节结构或挪动内容后必做）：

```bash
python -I scripts/checklinks.py            # 检查 _build/html 里的站内链接和锚点
python -I scripts/capture/checkrefs.py     # 检查图片引用
```

内容的详略取舍、提示框写法、“本章要点”框等写作约定见 [贡献指南](source/appendix/contributing.md)。
手册以网页版为主，PDF 够用即可。

网页里的流程图不依赖外部 CDN：mermaid 随站点自带（`source/_static/js/vendor/`，升级方法见其中的 README），
由 `conf.py` 的 `localize_mermaid` 钩子在构建时替换扩展默认的 CDN 加载脚本，所以直接双击 `_build/html/index.html`、
断网、正式网站三种情况下流程图都能显示。公式（MathJax）仍从 CDN 加载，断网时公式显示为源码，不影响其他内容。

流程图的外观（字体、配色、按角色着色的节点类）统一配置在 `source/mermaid-config.json`，网页端和 PDF 端共用：
网页由 `conf.py` 把它交给 `mermaid.initialize`，PDF 由 mermaid-cli 的 `--configFile` 读取。
示意图不是 mermaid，由 `scripts/figures/` 下的脚本生成：`make_figures.py` 画第 2 章的原理图，
`make_concept_figures.py` 画第 2、3、5、6 章的概念图；都同时输出 SVG 和 PDF 到 `source/_static/images/fig/`，
页面里用 ```` ```{figure} …/名字.* ```` 引用。画图约定见贡献指南的“图”一节。画图约定见贡献指南的“图”一节。

## 生成 PDF

需要 XeLaTeX（TeX Live）和 mermaid-cli（`npm install -g @mermaid-js/mermaid-cli`）：

```bash
sphinx-build -b latex source _build/latex
cd _build/latex
xelatex mtdatapro.tex
xelatex mtdatapro.tex
```

产物是 `_build/latex/mtdatapro.pdf`。流程图由 mermaid-cli 渲染成 PDF（按图形大小出页）；
Windows 下 `mmdc.cmd` 的路径和无头浏览器的选择已在 `source/conf.py` 里处理。

PDF 专用的排版处理都在 `conf.py` 里，各有注释说明：以反斜杠结尾的行内代码后面紧跟中文标点时的
xeCJK 死循环、★ 和 emoji 等符号的字体回退、目录标题，以及章号——正文里的“第 1 章…第 8 章”指
`chapters/chapter1`~`chapter8`，其余文档的标题前标了一行 `{.unnumbered}`，在 PDF 里不参与章编号。
`index.md` 的 toctree 在 PDF 构建时由 `setup()` 挪到“推荐阅读路径”一节之外，各文档才会成为独立的章。
以后新增不应编号的文档，照例在标题前加一行 `{.unnumbered}`。

## 参与贡献

See [Contributing Guide](https://github.com/EMWPJ/MTDataPro-docs/blob/main/source/appendix/contributing.md).

## License

MIT License - see [LICENSE](LICENSE) file.
