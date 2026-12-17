project = "MTDataPro 中文手册"
copyright = "2026, 王培杰"
author = "王培杰"
version = "1.9"
release = "1.9.8.15"

exclude_patterns = ["chapters/chapter5-tdn.md"]  # TDN 未开发成熟, 暂不发布
language = "zh_CN"


extensions = [
    "myst_parser",
    "sphinx.ext.intersphinx",
    "sphinx.ext.viewcode",
    "sphinx_copybutton",
    "sphinx_sitemap",
    "sphinxcontrib.mermaid",
    # "sphinx_docxbuilder",  # DISABLED - import error with Sphinx 9.x
]

myst_enable_extensions = [
    "amsmath",
    "attrs_block",
    "attrs_inline",
    "colon_fence",
    "deflist",
    "dollarmath",
    "html_admonition",
    "html_image",
    "linkify",
    "substitution",
    "tasklist",
]

# 流程图的统一外观(字体、配色、按角色着色的节点类)放在 mermaid-config.json, 网页和 PDF 共用这一份:
# 网页端由 setup() 里的 localize_mermaid 把它交给 mermaid.initialize, PDF 端由 mermaid-cli 的 --configFile 读取。
# 说明书里的流程图用这些节点类区分角色: start(起点) key(关键步骤/推荐做法) decide(判断) result(结果) warn(注意) ui(界面) sub(次要)。
import json as _json
import os as _os

_conf_dir = _os.path.dirname(_os.path.abspath(globals().get("__file__") or _os.path.join(_os.getcwd(), "conf.py")))
_mermaid_config_file = _os.path.join(_conf_dir, "mermaid-config.json").replace("\\", "/")
with open(_mermaid_config_file, encoding="utf-8") as _f:
    _mermaid_config = _json.load(_f)

mermaid_version = "11.12.3"  # 与 _static/js/vendor/mermaid.min.js 的版本一致

# LaTeX/PDF 输出要用 mermaid-cli 把流程图渲染成图片。Windows 上 npm 安装的是 mmdc.cmd 垫片,
# 子进程按裸名 mmdc 找不到它(流程图会整批缺失), 这里解析出完整可执行路径; 未安装时保持默认值。
# 扩展内部用 shlex.split 拆分命令, 反斜杠会被当成转义符, 所以统一成正斜杠。
import glob as _glob
import os as _os
import shutil as _shutil

_mermaid_cli = _shutil.which("mmdc.cmd") or _shutil.which("mmdc")
if _mermaid_cli:
    mermaid_cmd = _mermaid_cli.replace("\\", "/")

# mermaid-cli 靠 puppeteer 启动无头浏览器出图, 而 puppeteer 默认只认它自己下载的 chrome-headless-shell,
# 没下载时报 "Could not find Chrome"(PDF 里流程图整批缺失)。未显式指定浏览器时, 依次用 puppeteer
# 缓存里的 Chrome、系统自带的 Edge 顶上; 都找不到就不干预。HTML 输出在浏览器里现场画图, 不受影响。
if not _os.environ.get("PUPPETEER_EXECUTABLE_PATH"):
    _puppeteer_cache = _os.environ.get("PUPPETEER_CACHE_DIR") or _os.path.join(
        _os.path.expanduser("~"), ".cache", "puppeteer")
    _browsers = sorted(_glob.glob(_os.path.join(_puppeteer_cache, "chrome", "*", "*", "chrome.exe")), reverse=True)
    _browsers.append(_os.path.join(_os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)"),
                                   "Microsoft", "Edge", "Application", "msedge.exe"))
    _browsers = [_p for _p in _browsers if _os.path.isfile(_p)]
    if _browsers:
        _os.environ["PUPPETEER_EXECUTABLE_PATH"] = _browsers[0]

# mermaid-cli 默认导出整页 Letter 大小的 PDF(图形只占左上角), 排进 PDF 前要让它按图形大小出页(--pdfFit)。
# 不用扩展自带的 pdfcrop 裁边: 它遇到带反斜杠的绝对路径会去建符号链接, 普通权限下直接失败。
mermaid_params = ["--pdfFit", "--configFile", _mermaid_config_file]

templates_path = ["_templates"]

html_theme = "sphinx_rtd_theme"
html_theme_options = {
    "logo_only": False,
    "prev_next_buttons_location": "bottom",
    "style_external_links": False,
    "style_nav_header_background": "#2980B9",
    # 左侧导航只展开当前页面的节标题(到二级), 其他页面只列页名。全部展开时每页的导航有 600 多项, 找不到重点。
    "collapse_navigation": True,
    "sticky_navigation": True,
    "navigation_depth": 2,
    "includehidden": True,
    "titles_only": False,
    "flyout_display": "hidden",
}

html_static_path = ["_static"]
html_css_files = ["css/custom.css"]
html_js_files = ["mathjax-init.js"]

source_suffix = {
    ".rst": "restructuredtext",
    ".md": "markdown",
}

myst_heading_anchors = 3
myst_url_schemes = ("http", "https", "mailto")
myst_fence_as_directive = ["mermaid"]

intersphinx_mapping = {
    "python": ("https://docs.python.org/3", None),
}

# Sitemap configuration
html_baseurl = "https://emwpj.github.io/MTDataPro-docs/"
sitemap_url_scheme = "https://emwpj.github.io/MTDataPro-docs/{lang}"

html_title = "MTDataPro 中文手册"
html_short_title = "MTDataPro"
html_last_updated_fmt = "%Y 年 %m 月 %d 日"
html_show_sourcelink = True
html_show_sphinx = True
html_show_copyright = True

html_sidebars = {
    "**": [
        "sidebar/brand.html",
        "sidebar/search.html",
        "sidebar/scroll.html",
        "sidebar/ethical-ads.html",
    ]
}

# MathJax configuration
mathjax3_config = {
    "options": {
        "processHtmlClass": "math",
    },
    "tex2jax": {
        "inlineMath": [["$", "$"], ["\\(", "\\)"]],
        "displayMath": [["$$", "$$"], ["\\[", "\\]"]],
    },
    "startup": {
        "pageReady": "MathJax.startup.promise.then(() => MathJax.typesetPromise())"
    },
}

# LaTeX configuration for PDF output
latex_documents = [
    ("index", "mtdatapro.tex", "MTDataPro 中文手册", "王培杰", "manual"),
]

latex_toplevel_sectioning = "chapter"
latex_show_urls = "inline"
latex_engine = "xelatex"
# XeLaTeX engine is used for PDF generation with CJK support
latex_elements = {
    "papersize": "a4",
    "pointsize": "10pt",
    # xeCJK 遇到紧跟在盒子后面的全角左标点(如“（”)时, 要用 \lastbox 把行末的盒子取出来, 判断标点是否在行首。
    # 但 Sphinx 为了让行内代码里的反斜杠处可以断行, 把反斜杠排成 discretionary 之后的 \copy 盒子,
    # TeX 不允许用 \lastbox 取走这种盒子, xeCJK 的循环就停不下来——编译会无声卡死(例如
    # 以反斜杠结尾的行内代码后面紧跟中文左括号)。在反斜杠后面补一个零宽 kern, 列表末尾不再是盒子即可。
    "preamble": r"""
\makeatletter
\protected\def\sphinxtextbackslashbreakafter
  {\discretionary{\sphinx@textbackslash}{\sphinxafterbreak}{\sphinx@textbackslash}\kern\z@}
% Sphinx 载入时已用 \let 把 \sphinxtextbackslash 指向旧定义, 必须重新指向一次
\let\sphinxtextbackslash\sphinxtextbackslashbreakafter
\makeatother

% 正文里的 ★(默认标记)、下标字母和 emoji 不在 TeX 字体里, 默认会被静默丢弃。
% 系统装有 Segoe UI Symbol(Windows 自带)时用它补上; 没有则保持默认行为。
\usepackage{newunicodechar}
\IfFontExistsTF{Segoe UI Symbol}{%
  \newfontfamily\symbolsfont{Segoe UI Symbol}[BoldFont=*, ItalicFont=*]%
  \newunicodechar{★}{{\symbolsfont\char"2605}}%
  \newunicodechar{ₘ}{{\symbolsfont\char"2098}}%
  \newunicodechar{ₚ}{{\symbolsfont\char"209A}}%
  \newunicodechar{💡}{{\symbolsfont\char"1F4A1}}%
  \newunicodechar{📋}{{\symbolsfont\char"1F4CB}}%
  \newunicodechar{📖}{{\symbolsfont\char"1F4D6}}%
  \newunicodechar{📊}{{\symbolsfont\char"1F4CA}}%
  \newunicodechar{🎯}{{\symbolsfont\char"1F3AF}}%
  \newunicodechar{🚀}{{\symbolsfont\char"1F680}}%
  \newunicodechar{🌍}{{\symbolsfont\char"1F30D}}%
  \newunicodechar{📦}{{\symbolsfont\char"1F4E6}}%
  \newunicodechar{🔧}{{\symbolsfont\char"1F527}}%
  \newunicodechar{📝}{{\symbolsfont\char"1F4DD}}%
  \newunicodechar{📁}{{\symbolsfont\char"1F4C1}}%
  \newunicodechar{✅}{{\symbolsfont\char"2705}}%
  \newunicodechar{❌}{{\symbolsfont\char"274C}}%
  \newunicodechar{🗺}{{\symbolsfont\char"1F5FA}}%
  \newunicodechar{📍}{{\symbolsfont\char"1F4CD}}%
  \newunicodechar{⏰}{{\symbolsfont\char"23F0}}%
  \newunicodechar{🔄}{{\symbolsfont\char"1F504}}%
  \newunicodechar{💾}{{\symbolsfont\char"1F4BE}}%
  \newunicodechar{🔊}{{\symbolsfont\char"1F50A}}%
  \newunicodechar{📥}{{\symbolsfont\char"1F4E5}}%
  \newunicodechar{🔍}{{\symbolsfont\char"1F50D}}%
  \newunicodechar{⚙}{{\symbolsfont\char"2699}}%
  \newunicodechar{📐}{{\symbolsfont\char"1F4D0}}%
  \newunicodechar{^^^^fe0f}{}% emoji 后面的变体选择符(U+FE0F, 此处用 XeTeX 的 ^^^^ 写法避免源码里出现不可见字符): 不占位
}{}
% 指南针 emoji(U+1F9ED, 第 3 章“磁偏角”一行的图标)在 Segoe UI Symbol 里也没有, 用正北箭头代替
\newunicodechar{🧭}{↑}

% 目录标题: Sphinx 会把第一个 toctree 的标题(这里是导航分组名“1 软件简介”)用作目录标题, 改回“目录”。
\addto\captionsenglish{\renewcommand{\contentsname}{目录}}

% 不编号的章/节。Sphinx 的 LaTeX 输出只会生成带编号的节命令, 标题前带 {.unnumbered} 的节由 setup()
% 改写成这个宏: 标题照常排版, 目录里按 tocdepth 收录(和带编号的章一致), 页脚的章名不带章号。
\makeatletter
\newcommand{\mtdpunnumbered}[2]{%
  \csname #1\endcsname*{#2}%
  \phantomsection
  \expandafter\ifx\csname #1\endcsname\chapter \markboth{#2}{}\fi
  \@ifundefined{toclevel@#1}{\addcontentsline{toc}{#1}{#2}}{%
    \ifnum\@nameuse{toclevel@#1}>\c@tocdepth\else\addcontentsline{toc}{#1}{#2}\fi}%
}
\makeatother
""",
}

# Word document configuration
docx_documents = [
    ("index", "MTDataPro中文手册.docx", "MTDataPro 中文手册", "王培杰", "general"),
]
docx_cover = True
docx_numbering = True


def setup(app):
    """PDF 输出: 把标题前标了 ``{.unnumbered}`` 的节写成不编号的章/节。

    Sphinx 的 LaTeX 输出本身不认这个标记, 总是生成带编号的节命令。手册正文用“第 1 章…第 8 章”指代
    chapters/chapter1~8, 所以简介、安装、快速入门、附录等文档在标题前标了 ``{.unnumbered}``,
    PDF 里的章号才和正文一致。网页输出不受影响(只是给节加了一个 class)。
    """
    from docutils import nodes
    from sphinx.writers import latex

    original_visit_title = latex.LaTeXTranslator.visit_title

    def visit_title(self, node):
        section = node.parent if isinstance(node.parent, nodes.section) else None
        while section is not None and "unnumbered" not in section["classes"]:
            section = section.parent if isinstance(section.parent, nodes.section) else None
        if section is not None and not self.this_is_the_title:
            # 沿用原实现的收尾: 闭合花括号 + 换行 + 节的链接锚点
            self.body.append("\\mtdpunnumbered{%s}{" % self.sectionnames[self.sectionlevel])
            self.context.append("}" + latex.CR + self.hypertarget_to(node.parent))
            return
        original_visit_title(self, node)

    latex.LaTeXTranslator.visit_title = visit_title

    from sphinx import addnodes

    def latex_index_toctrees(app, doctree):
        """index.md 的“推荐阅读路径”一节排在 toctree 之前; LaTeX 按节的嵌套给 toctree 里的文档定层级,
        toctree 留在节内会让全部文档降一级。PDF 构建时把它挪到节外(文档顶层), 网页构建不动。"""
        if app.builder.format != "latex" or doctree.settings.env.docname != app.config.root_doc:
            return
        for toctree in list(doctree.findall(addnodes.toctree)):
            toctree.parent.remove(toctree)
            doctree.append(toctree)

    app.connect("doctree-read", latex_index_toctrees)

    # 网页输出: 流程图库 mermaid 不从 CDN 加载, 改用站点自带的副本(见 _static/js/vendor/README.md)。
    # sphinxcontrib-mermaid 会在页面里加入一段内联的模块脚本(import mermaid from "<CDN 地址>")和一个 d3 脚本。
    # 这个钩子在它之后执行, 把这两段去掉, 换成本地的 mermaid.min.js 和一句初始化。
    # 用普通 <script> 而不是 ES 模块, 是因为浏览器不允许 file:// 打开的页面加载本地模块文件。
    def localize_mermaid(app, pagename, templatename, context, doctree):
        if app.builder.format != "html":
            return
        scripts = getattr(app.builder, "_js_files", None)
        if not scripts:
            return
        from sphinx.builders.html._assets import _JavaScript

        def is_cdn_mermaid(script):
            body = script.attributes.get("body") or ""
            return "import mermaid from" in body or str(script.filename).endswith("d3.min.js")

        kept = [s for s in scripts if not is_cdn_mermaid(s)]
        if len(kept) == len(scripts):
            return  # 本页没有加入扩展的脚本
        scripts[:] = kept
        priority = int(app.config.mermaid_js_priority)
        local = "_static/js/vendor/mermaid.min.js"  # Sphinx 的 add_js_file 会自动加 _static/ 前缀, 这里直接构造对象要自己写
        if not any(str(s.filename) == local for s in scripts):
            scripts.append(_JavaScript(local, priority=priority))
            scripts.append(_JavaScript("", priority=priority + 1,
                                       body="mermaid.initialize(%s);" % _json.dumps(dict(_mermaid_config, startOnLoad=True),
                                                                                    ensure_ascii=False)))

    app.connect("html-page-context", localize_mermaid)
