"""Typed MotoGP client for the Crawlora hosted API."""

from .platform import MotoGPClient, AsyncMotoGPClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = MotoGPClient
AsyncClient = AsyncMotoGPClient
__version__ = '0.1.0'
DISPLAY_NAME = 'MotoGP'
PLATFORM = 'motogp'
CONTRACT_REVISION = 'sha256:be7f6206f0d28db10fbebadd4d728b357f0af0bf366dcfa940f120eeb844baae'

__all__ = [
    "MotoGPClient", "AsyncMotoGPClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
