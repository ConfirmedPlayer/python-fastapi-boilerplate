import asyncio
import sys

from loguru import logger

lock = asyncio.Lock()


def configure_logging() -> None:
    logger.add(sink=sys.stderr)

    logger.add(sink='logs.log', rotation='500 MB')
