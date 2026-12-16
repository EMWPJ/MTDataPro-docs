"""检查构建产物里的站内链接、页内锚点和图片/脚本引用。

用法(在 docs-site 目录下):
    python -I scripts/checklinks.py [构建输出目录]

默认检查 _build/html。逐页收集 <a href> 里指向站内页面的链接, 报出目标页面不存在、
或目标页面里没有对应 id 的锚点; 同时检查 <img>/<script> 引用的本地文件是否存在。
外部链接(http/https/mailto)不检查。
退出码: 有问题为 1。
"""
import os
import re
import sys
from html import unescape
from urllib.parse import unquote, urlsplit

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

HREF_RE = re.compile(r"<a\b[^>]*?\shref=\"([^\"]*)\"", re.I)
SRC_RE = re.compile(r"<(?:img|script)\b[^>]*?\ssrc=\"([^\"]*)\"", re.I)
ID_RE = re.compile(r"\sid=\"([^\"]+)\"")
EXTERNAL = ("http://", "https://", "mailto:", "ftp://", "data:")


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "_build", "html")
    pages = {}
    for base, _dirs, files in os.walk(out):
        for f in files:
            if f.endswith(".html"):
                full = os.path.join(base, f)
                pages[os.path.relpath(full, out).replace("\\", "/")] = open(full, encoding="utf-8").read()
    ids = {rel: set(ID_RE.findall(html)) for rel, html in pages.items()}

    problems = []
    checked = 0
    for rel, html in sorted(pages.items()):
        folder = os.path.dirname(rel)
        for href in HREF_RE.findall(html):
            href = unescape(href)
            if href.startswith(EXTERNAL):
                continue
            parts = urlsplit(href)
            if parts.scheme or parts.netloc:
                continue
            path = unquote(parts.path)
            anchor = unquote(parts.fragment)
            if path == "":
                target = rel  # 页内锚点
            elif path.endswith(".html"):
                target = os.path.normpath(os.path.join(folder, path)).replace("\\", "/")
            else:
                continue  # 图片、下载文件等资源走下面的 src 检查
            checked += 1
            if target not in pages:
                problems.append("%s -> %s (页面不存在)" % (rel, href))
            elif anchor and anchor not in ids[target]:
                problems.append("%s -> %s (锚点不存在)" % (rel, href))
        for src in SRC_RE.findall(html):
            src = unescape(src)
            if src.startswith(EXTERNAL):
                continue
            full = os.path.normpath(os.path.join(out, folder, unquote(urlsplit(src).path)))
            if not os.path.isfile(full):
                problems.append("%s -> %s (资源不存在)" % (rel, src))

    print("检查了 %d 个页面的 %d 个站内链接" % (len(pages), checked))
    for p in problems:
        print("  " + p)
    if not problems:
        print("全部有效")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
