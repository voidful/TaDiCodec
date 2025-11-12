"""TaDiCodec Python package

Lightweight namespace for pipelines and training entry points.

Usage:
    import tadicodec
    from tadicodec.models.tts.tadicodec.inference_tadicodec import TaDiCodecPipline
"""
from importlib.metadata import version, PackageNotFoundError

try:
    __version__ = version("tadicodec")
except PackageNotFoundError:  # during editable install prior to build metadata
    __version__ = "0.1.0"

# Re-export models namespace via alias package for convenience imports
from . import models  # noqa: F401

__all__ = ["__version__", "models"]
