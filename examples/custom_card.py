"""自定义 HTML、CSS 与内存图片资源"""

from dataclasses import replace
from html import escape

from arclet.entari import Image, MessageChain, command
from entari_plugin_takumi import takumi_config, html2img  # entari: plugin
from takumi_py import ImageResource

_LOGO = b"""\
<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" fill="none" version="1.1" width="96" height="96" viewBox="0 0 39 39">
  <path d="M36.387493,9.75L19.5,0L2.6125042,9.75L2.6125047,29.249998L19.5,39L36.387493,29.249998L36.387493,9.75ZM33.387493,11.48205L19.5,3.4641016L5.612504,11.482051L5.612505,27.517948L19.5,35.5359L33.387493,27.517948L33.387493,11.48205Z" fill-rule="evenodd" fill="#2565C2" fill-opacity="1"/>
</svg>
"""  # noqa: E501

_CARD_CSS = """
.profile-card {
  display: flex;
  align-items: center;
  gap: 24px;
  padding: 32px;
  border-radius: 20px;
  color: #24292f;
  background: #ffffff;
}
.profile-card img {
  width: 96px;
  height: 96px;
  border-radius: 24px;
}
.profile-card h1, .profile-card p {
  margin: 0;
}
.profile-card p {
  margin-top: 8px;
  color: #57606a;
}
"""


def render_profile_card(title: str, subtitle: str) -> bytes:
    html = f"""
    <section class="profile-card" lang="zh-CN">
      <img src="memory://takumi-logo" alt="Takumi logo">
      <div>
        <h1>{escape(title)}</h1>
        <p>{escape(subtitle)}</p>
      </div>
    </section>
    """
    options = replace(
        takumi_config.render.to_options(),
        width=720,
        height=None,
        images=(ImageResource("memory://takumi-logo", _LOGO),),
        lang="zh-CN",
    )
    return html2img(
        html,
        stylesheets=[_CARD_CSS],
        render_options=options,
    )


@command.on("profile-card {title} {subtitle}")
def profile_card(title: str, subtitle: str) -> MessageChain:
    return MessageChain(Image.of(raw=render_profile_card(title, subtitle)))
