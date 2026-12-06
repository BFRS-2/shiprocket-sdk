"""Shiprocket API SDK for Python (preview). Docs: https://apidocs.shiprocket.in"""

from ._operations import DEFAULT_BASE_URL, OPERATIONS, Operation
from ._version import __version__
from .client import SERVICEABILITY_BASE_URL, Shiprocket
from .errors import ShiprocketError, redact_headers

__all__ = [
    "DEFAULT_BASE_URL",
    "OPERATIONS",
    "SERVICEABILITY_BASE_URL",
    "Operation",
    "Shiprocket",
    "ShiprocketError",
    "__version__",
    "redact_headers",
]
