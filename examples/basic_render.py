"""最小的文本与 Markdown 转图片命令"""

from arclet.entari import Image, MessageChain, command
from entari_plugin_takumi import md2img, text2img  # entari: plugin


def _image(data: bytes) -> MessageChain:
    return MessageChain(Image.of(raw=data))


@command.command("textimg <...content>")
def render_text(content: command.Match[MessageChain]) -> MessageChain:
    return _image(text2img(content.result.extract_plain_text(), width=720))


@command.command("mdimg <...content>")
def render_markdown(content: command.Match[MessageChain]) -> MessageChain:
    return _image(md2img(content.result.extract_plain_text(), width=720))
