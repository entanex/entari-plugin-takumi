from collections.abc import Mapping, Sequence
from dataclasses import replace
from pathlib import Path

from arclet.entari import plugin
from arclet.entari.plugin.model import PluginRole
from takumi_py import HtmlOptions, RenderOptions
from takumi_py.options import UNSET, UnsetType
from takumi_py.template import render_template_to_html

from .config import Config
from .converter import MarkdownConverter, convert_text
from .service import TakumiService

__version__ = "0.1.0"

plugin.metadata(
    "Takumi 服务",
    PluginRole.LIBRARY,
    [{"name": "KomoriDev", "email": "mute231010@gmail.com"}],
    __version__,
    description="基于 Takumi-Python 的 HTML、Markdown 与 Jinja 图片渲染服务。",
    urls={"repository": "https://github.com/entanex/entari-plugin-takumi"},
    config=Config,
)

_config = plugin.get_config(Config)
_renderer = plugin.add_service(
    TakumiService(
        load_default_fonts=_config.load_default_fonts,
        fonts=_config.load_fonts(),
    )
)

takumi = _renderer
takumi_config = _config

_DEFAULT_STYLESHEETS = _renderer.compile_html_stylesheets(
    _config.styles.load_stylesheets()
)
_DEFAULT_RENDER_OPTIONS = _config.render.to_options()
_DEFAULT_HTML_OPTIONS = _config.html.to_options()

_md_converter = MarkdownConverter()


def text2img(
    text: str,
    *,
    width: int | None | UnsetType = UNSET,
    stylesheets: Sequence[str] | None = None,
    html_options: HtmlOptions | None = None,
    render_options: RenderOptions | None = None,
) -> bytes:
    """将纯文本渲染为图片。"""
    options = render_options or _DEFAULT_RENDER_OPTIONS
    if width is not UNSET:
        options = replace(options, width=width)
    return html2img(
        convert_text(text),
        stylesheets=stylesheets,
        html_options=html_options,
        render_options=options,
    )


def md2img(
    markdown: str,
    *,
    width: int | None | UnsetType = UNSET,
    stylesheets: Sequence[str] | None = None,
    html_options: HtmlOptions | None = None,
    render_options: RenderOptions | None = None,
) -> bytes:
    """将 Markdown 渲染为图片。"""
    options = render_options or _DEFAULT_RENDER_OPTIONS
    if width is not UNSET:
        options = replace(options, width=width)
    return html2img(
        _md_converter.convert(markdown),
        stylesheets=stylesheets,
        html_options=html_options,
        render_options=options,
    )


def html2img(
    html: str,
    *,
    stylesheets: Sequence[str] | None = None,
    html_options: HtmlOptions | None = None,
    render_options: RenderOptions | None = None,
) -> bytes:
    """将 HTML 渲染为图片。"""
    compiled = _renderer.compile_html(
        html,
        html_options=html_options or _DEFAULT_HTML_OPTIONS,
    )
    compiled_stylesheets = (
        compiled.stylesheets
        + _DEFAULT_STYLESHEETS
        + _renderer.compile_html_stylesheets(stylesheets)
    )
    return _renderer.render_compiled(
        compiled.node,
        stylesheets=compiled_stylesheets,
        options=render_options or _DEFAULT_RENDER_OPTIONS,
    )


def template2html(
    template_path: str | Path,
    template_name: str,
    context: Mapping[str, object],
) -> str:
    """使用 Jinja 模板生成 HTML"""
    return render_template_to_html(
        template_name,
        context,
        template_dir=template_path,
    )


def template2img(
    template_path: str | Path,
    template_name: str,
    context: Mapping[str, object],
    *,
    stylesheets: Sequence[str] | None = None,
    html_options: HtmlOptions | None = None,
    render_options: RenderOptions | None = None,
) -> bytes:
    """使用 Jinja 模板生成图片"""
    return html2img(
        template2html(template_path, template_name, context),
        stylesheets=stylesheets,
        html_options=html_options,
        render_options=render_options,
    )


__all__ = [
    "HtmlOptions",
    "MarkdownConverter",
    "RenderOptions",
    "takumi",
    "takumi_config",
    "convert_text",
    "html2img",
    "md2img",
    "template2html",
    "template2img",
    "text2img",
]
