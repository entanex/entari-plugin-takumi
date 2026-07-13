"""使用 Jinja 模板生成卡片"""

from dataclasses import replace
from pathlib import Path

from arclet.entari import Image, MessageChain, command
from entari_plugin_takumi import takumi_config, template2img  # entari: plugin

_EXAMPLE_DIR = Path(__file__).parent
_TEMPLATE_DIR = _EXAMPLE_DIR / "templates"
_STYLESHEET = (_EXAMPLE_DIR / "styles" / "score-card.css").read_text(encoding="utf-8")


def render_score_card(name: str, score: int) -> bytes:
    options = replace(
        takumi_config.render.to_options(),
        width=640,
        height=None,
        lang="zh-CN",
    )
    return template2img(
        _TEMPLATE_DIR,
        "score-card.html.jinja",
        {"name": name, "score": score},
        stylesheets=[_STYLESHEET],
        render_options=options,
    )


@command.on("score-card {name} {score}")
def score_card(name: str, score: int) -> MessageChain:
    return MessageChain(Image.of(raw=render_score_card(name, score)))
