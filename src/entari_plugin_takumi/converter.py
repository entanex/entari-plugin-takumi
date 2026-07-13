"""将指定类型转换为 HTML
移植自 https://github.com/GraiaCommunity/graiax-text2img-playwright

MIT License

Copyright (c) 2022 GraiaCommunity

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

from __future__ import annotations

from enum import Enum
from typing import overload
from collections.abc import Sequence

from markdown_it import MarkdownIt
from mdit_py_emoji import emoji_plugin
from mdit_py_plugins.anchors.index import anchors_plugin
from mdit_py_plugins.footnote.index import footnote_plugin
from mdit_py_plugins.front_matter.index import front_matter_plugin
from mdit_py_plugins.tasklists import tasklists_plugin

from .plugins import container
from .plugins.code import code_plugin
from .plugins.code.highlighter import Highlighter
from .utils import MdPlugin, MdPluginBase


def convert_text(text: str) -> str:
    """将纯文本转换为 HTML 代码

    Args:
        text (str): 待转换的文本

    Returns:
        str: 生成的 HTML 代码
    """
    text = text.replace("\r\n", "\n").replace("\r", "\n").strip()
    return "".join(
        (
            '<div class="container">',
            "".join(f"<p>{s}</p>" for s in text.split("\n")),
            "</div>",
        )
    )


class DefaultPlugin(Enum):
    """默认 MarkdownIt 插件"""

    emoji = MdPlugin(emoji_plugin)
    anchors = MdPlugin(anchors_plugin)
    footnote = MdPlugin(footnote_plugin)
    front_matter = MdPlugin(front_matter_plugin)
    task_lists = MdPlugin(tasklists_plugin)
    code = MdPlugin(code_plugin)

    @property
    def plugin(self) -> MdPlugin:
        return self.value


class MarkdownConverter:
    """Markdown To Html 转换器

    Args:
        md (MarkdownIt, optional): MarkdownIt 实例. 默认为 None.
        default_plugins (Sequence[DefaultPlugin], optional): 默认的 MarkdownIt 插件.
            如不需要或仅需部分，请自行传入包含 DefaultPlugin 的 list 或 tuple.
        extra_plugins (Sequence[MdPluginBase], optional): 额外的 MarkdownIt 插件.
            默认包含 VitePress 自带的 Container，如不需要或仅需部分，
            请自行传入包含 MdPlugin 的 list 或 tuple.
        highlighter (Highlighter, optional): 代码高亮器。如需改变代码高亮样式，
            请传入此参数并更改渲染器使用的内置 CSS.
    """

    md: MarkdownIt

    @overload
    def __init__(
        self,
        md: None = None,
        *,
        default_plugins: Sequence[DefaultPlugin] = ...,
        extra_plugins: Sequence[MdPluginBase] = ...,
        highlighter: Highlighter = Highlighter(),
    ): ...

    @overload
    def __init__(
        self,
        md: MarkdownIt,
        *,
        default_plugins: Sequence[DefaultPlugin] = ...,
        extra_plugins: Sequence[MdPluginBase] = ...,
    ): ...

    def __init__(
        self,
        md: MarkdownIt | None = None,
        *,
        default_plugins: Sequence[DefaultPlugin] = (
            DefaultPlugin.emoji,
            DefaultPlugin.anchors,
            DefaultPlugin.footnote,
            DefaultPlugin.front_matter,
            DefaultPlugin.task_lists,
            DefaultPlugin.code,
        ),
        extra_plugins: Sequence[MdPluginBase] = (
            container.TIP,
            container.WARNING,
            container.DANGER,
        ),
        highlighter: Highlighter = Highlighter(),
    ) -> None:
        self.md = md or MarkdownIt("gfm-like", {"highlight": highlighter}).enable(
            "table"
        )
        for d in default_plugins:
            d.value.apply(self.md)
        for p in extra_plugins:
            p.apply(self.md)

    def convert(
        self,
        content: str,
    ) -> str:
        """转换 Markdown 文本至 HTML 代码

        Args:
            content (str): 要被转换为 HTML 的 Markdown 文本

        Returns:
            str: 生成的 HTML 代码
        """
        return f'<div class="markdown-body">{self.md.render(content)}</div>'
