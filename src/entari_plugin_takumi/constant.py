from enum import Enum
from importlib.resources import files

_CSS_ROOT = files("entari_plugin_takumi.css")


class BuiltinCSS(Enum):
    """内置 CSS"""

    reset = (_CSS_ROOT / "reset.css").read_text(encoding="utf-8")
    github = (_CSS_ROOT / "github.css").read_text(encoding="utf-8")
    one_dark = (_CSS_ROOT / "one-dark.css").read_text(encoding="utf-8")
    container = (_CSS_ROOT / "container.css").read_text(encoding="utf-8")
