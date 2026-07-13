# entari-plugin-takumi

基于 [Takumi-Python](https://github.com/BalconyJH/takumi-py) 的 Entari 图片渲染插件，支持纯文本、Markdown、HTML 和 Jinja 模板转图片。

## 安装

```bash
uv add entari-plugin-takumi
```

## 配置

在 `entari.yml` 中启用：

```yaml
plugins:
  takumi: {}
```

完整配置见 [`entari.yml`](./entari.yml)。

Takumi 内置字体主要覆盖拉丁字符。需要稳定渲染中文时，可以注册本地字体：

```yaml
plugins:
  takumi:
    fonts:
      - path: ./assets/NotoSansCJKsc-Regular.otf
        name: Noto Sans CJK SC
        weight: 400
        generic_family: sans-serif
    render:
      font_families: ["Noto Sans CJK SC"]
      lang: zh-CN
```

## 使用

### 文本与 Markdown

```python
from arclet.entari import Image, MessageChain, command
from entari_plugin_takumi import md2img  # entari: plugin


@command.command("mdimg <...content>")
def render_markdown(content: command.Match[MessageChain]) -> MessageChain:
    markdown = content.result.extract_plain_text()
    return MessageChain(Image.of(raw=md2img(markdown, width=720)))
```

渲染函数是同步函数，不需要 `await`。

### 自定义 HTML

```python
from entari_plugin_takumi import html2img  # entari: plugin
from takumi_py import RenderOptions

image = html2img(
    '<section class="card">Hello Takumi</section>',
    stylesheets=[".card { padding: 32px; background: white; }"],
    render_options=RenderOptions(width=720, height=None),
)
```

### Jinja 模板

```python
from pathlib import Path

from entari_plugin_takumi import template2img  # entari: plugin

image = template2img(
    Path("templates"),
    "card.html.jinja",
    {"title": "Takumi", "score": 1280},
)
```

## 可用接口

- `text2img`：纯文本转图片
- `md2img`：Markdown 转图片
- `html2img`：HTML 转图片
- `template2html`：Jinja 模板转 HTML
- `template2img`：Jinja 模板转图片
- `takumi`：共享的 Takumi 原生渲染器

额外 CSS 可以通过 `stylesheets` 传入。图片、字体和输出格式等选项通过 Takumi `RenderOptions` 控制。

## 示例

- [`examples/basic_render.py`](./examples/basic_render.py)：文本与 Markdown
- [`examples/custom_card.py`](./examples/custom_card.py)：自定义 HTML、CSS 与内存图片
- [`examples/template_card.py`](./examples/template_card.py)：Jinja 模板卡片

## 相关

- [`BalconyJH/takumi-py`](https://github.com/BalconyJH/takumi-py)：为 Takumi Rust 渲染器提供了 Python
- [`GraiaCommunity/graiax-text2img-playwright`](https://github.com/GraiaCommunity/graiax-text2img-playwright)：基于 Playwright 的适用于 Graia 的文转图工具

## 许可证

本项目使用 [MIT](./LICENSE) 许可证开源

```txt
THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
