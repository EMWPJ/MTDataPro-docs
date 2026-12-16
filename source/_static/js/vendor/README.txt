# 随站点自带的第三方脚本

网页里的流程图由浏览器端的 mermaid 绘制。sphinxcontrib-mermaid 扩展默认在运行时从 jsDelivr CDN 加载
mermaid 和 d3：CDN 不通时流程图空白，而且加载脚本排在页面头部，整页都要等它超时。国内网络下这种情况并不少见，
所以 mermaid 改为随站点自带，不再依赖外部 CDN。

| 文件 | 版本 | 许可 | 来源 |
|:---|:---|:---|:---|
| `mermaid.min.js` | mermaid 11.12.3 | MIT（`mermaid.LICENSE`） | 全局安装 mermaid-cli 后，原样复制其自带的 `@mermaid-js/mermaid-cli/node_modules/mermaid/dist/mermaid.min.js` |

这是给 `<script>` 标签用的单文件版，未做任何修改，所以用 `file://` 直接打开网页、本地服务器、正式网站三种方式都能加载。

## 页面是怎么用它的

`source/conf.py` 的 `setup()` 里有一个 `localize_mermaid` 钩子，在逐页生成时把扩展加入的两段脚本去掉：

- 那段内联的模块脚本（`import mermaid from "<CDN 地址>"`）。它用的是 ES 模块，浏览器不允许从 `file://` 打开的页面加载本地模块文件；
- d3。它只在开启流程图缩放时才用到，本手册没有开启。

然后换成 `<script src="…/mermaid.min.js">` 加一句 `mermaid.initialize({startOnLoad: true, theme: "default"})`。
扩展自带的样式（把流程图拉到正文宽度）也随之不再注入，流程图按自身大小显示，由 `custom.css` 控制。

升级 mermaid 时，重新复制一份 `mermaid.min.js` 并更新上表的版本号即可。

## 不需要的情形

只有网页版用到这个文件；PDF 里的流程图由 mermaid-cli 在构建时直接渲染成图片。
