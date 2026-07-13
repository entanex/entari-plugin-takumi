from collections.abc import Sequence

from launart import Launart, Service
from launart.status import Phase
from takumi_py import FontResourceInput, Renderer


class TakumiService(Service, Renderer):
    """Takumi 渲染服务"""

    id = "web.render/takumi"

    def __init__(
        self,
        *,
        load_default_fonts: bool = True,
        fonts: Sequence[FontResourceInput] | None = None,
    ) -> None:
        Service.__init__(self)
        Renderer.__init__(
            self,
            load_default_fonts=load_default_fonts,
            fonts=fonts,
        )

    @property
    def required(self) -> set[str]:
        return set()

    @property
    def stages(self) -> set[Phase]:
        return {"preparing", "blocking", "cleanup"}

    async def launch(self, manager: Launart) -> None:
        async with self.stage("preparing"):
            pass

        async with self.stage("blocking"):
            await manager.status.wait_for_sigexit()

        async with self.stage("cleanup"):
            pass
