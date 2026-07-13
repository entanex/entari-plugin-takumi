from pathlib import Path
from typing import Literal

from arclet.entari import BasicConfModel
from arclet.entari.config import model_field
from takumi_py import (
    FontResource,
    GenericFontFamily,
    HtmlOptions,
    HtmlStylePresets,
    ImageOutputFormat,
    RenderOptions,
)

from .constant import BuiltinCSS

BuiltinCSSName = Literal["reset", "github", "one_dark", "container"]


class FontConfig(BasicConfModel):
    """从本地文件注册一个 Takumi 字体"""

    path: Path = model_field(description="字体文件路径")
    name: str | None = model_field(default=None, description="CSS 字体族名称")
    weight: float | None = model_field(default=None, description="字体粗细")
    style: str | None = model_field(default=None, description="CSS font-style")
    subset_of: str | None = model_field(default=None, description="所属字体族")
    generic_family: GenericFontFamily | None = model_field(
        default=None,
        description="通用字体族",
    )

    def load(self) -> FontResource:
        try:
            data = self.path.read_bytes()
        except OSError as error:
            raise OSError(f"无法读取字体文件: {self.path}") from error
        return FontResource(
            data=data,
            name=self.name,
            weight=self.weight,
            style=self.style,
            subset_of=self.subset_of,
            generic_family=self.generic_family,
        )


class RenderConfig(BasicConfModel):
    """高层渲染函数使用的默认图片选项。"""

    width: int | None = model_field(default=800, description="默认图片宽度")
    height: int | None = model_field(
        default=None,
        description="默认图片高度；null 表示按内容计算",
    )
    format: ImageOutputFormat = model_field(default="png", description="图片格式")
    quality: int | None = model_field(default=None, description="有损图片质量")
    lossless: bool | None = model_field(default=None, description="是否无损编码")
    font_size: float = model_field(default=16.0, description="默认字号")
    device_pixel_ratio: float = model_field(
        default=1.0,
        description="设备像素比",
    )
    draw_debug_border: bool = model_field(
        default=False,
        description="是否绘制布局调试边框",
    )
    font_families: list[str] | None = model_field(
        default=None,
        description="默认字体回退顺序",
    )
    lang: str | None = model_field(default=None, description="默认 BCP-47 语言标签")

    def to_options(self) -> RenderOptions:
        return RenderOptions(
            width=self.width,
            height=self.height,
            format=self.format,
            quality=self.quality,
            lossless=self.lossless,
            font_size=self.font_size,
            device_pixel_ratio=self.device_pixel_ratio,
            draw_debug_border=self.draw_debug_border,
            font_families=(
                tuple(self.font_families) if self.font_families is not None else None
            ),
            lang=self.lang,
        )


class HtmlConfig(BasicConfModel):
    """Takumi HTML 解析器的默认选项"""

    presets: HtmlStylePresets = model_field(
        default="chromium",
        description="HTML 默认样式预设",
    )
    tailwind_property: str | None = model_field(
        default=None,
        description="读取 Tailwind 类名的属性",
    )
    max_depth: int | None = model_field(
        default=None,
        description="HTML 最大解析深度",
    )

    def to_options(self) -> HtmlOptions:
        return HtmlOptions(
            presets=self.presets,
            tailwind_property=self.tailwind_property,
            max_depth=self.max_depth,
        )


class StyleConfig(BasicConfModel):
    """高层渲染函数默认加载的 CSS"""

    builtin_css: list[BuiltinCSSName] = model_field(
        default_factory=lambda: ["reset", "github", "one_dark", "container"],
        description="启用的内置样式表及其层叠顺序",
    )
    css_files: list[Path] = model_field(
        default_factory=list,
        description="额外加载的 UTF-8 CSS 文件",
    )
    background_color: str | None = model_field(
        default="#fafafac0",
        description="默认页面背景色；null 表示不注入背景样式",
    )

    def load_stylesheets(self) -> tuple[str, ...]:
        stylesheets = [BuiltinCSS[name].value for name in self.builtin_css]
        for path in self.css_files:
            try:
                stylesheets.append(path.read_text(encoding="utf-8"))
            except OSError as error:
                raise OSError(f"无法读取自定义样式表: {path}") from error

        if self.background_color is not None:
            color = self.background_color
            stylesheets.append(f"body {{ background-color: {color}; }}")
            stylesheets.append(
                "@media (prefers-color-scheme: light) {"
                f" .markdown-body {{ --color-canvas-default: {color}; }}"
                " }"
            )
        return tuple(stylesheets)


class Config(BasicConfModel):
    """Entari Takumi 插件配置。"""

    load_default_fonts: bool = model_field(
        default=True,
        description="是否加载 Takumi 内置字体",
    )
    fonts: list[FontConfig] = model_field(
        default_factory=list,
        description="启动时注册的本地字体",
    )
    render: RenderConfig = model_field(
        default_factory=RenderConfig,
        description="默认图片渲染选项",
    )
    html: HtmlConfig = model_field(
        default_factory=HtmlConfig,
        description="默认 HTML 解析选项",
    )
    styles: StyleConfig = model_field(
        default_factory=StyleConfig,
        description="默认样式表配置",
    )

    def load_fonts(self) -> tuple[FontResource, ...]:
        return tuple(font.load() for font in self.fonts)
