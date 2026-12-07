import asyncio
import sys

import uvicorn

from app.config import Settings, get_settings
from app.main import app


def main() -> None:
    settings: Settings = get_settings()
    host: str = settings.server_host
    port: int = int(settings.server_port)

    if sys.platform != "win32":
        uvicorn.run(app, host=host, port=port, log_level="info", access_log=True)
        return

    config: uvicorn.Config = uvicorn.Config(
        app,
        host=host,
        port=port,
        log_level="info",
        access_log=True,
        loop="none",
    )
    server: uvicorn.Server = uvicorn.Server(config)
    asyncio.run(server.serve(), loop_factory=asyncio.SelectorEventLoop)


if __name__ == "__main__":
    main()