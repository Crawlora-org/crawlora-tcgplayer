"""Typed TCGplayer client for the Crawlora hosted API."""

from .platform import TCGplayerClient, AsyncTCGplayerClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = TCGplayerClient
AsyncClient = AsyncTCGplayerClient
__version__ = '0.1.0'
DISPLAY_NAME = 'TCGplayer'
PLATFORM = 'tcgplayer'
CONTRACT_REVISION = 'sha256:5072c3bb9a14dde6a244e67c0b4ab4432096ed8a4a6bc1b31e9daa7b0b5cf70e'

__all__ = [
    "TCGplayerClient", "AsyncTCGplayerClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
