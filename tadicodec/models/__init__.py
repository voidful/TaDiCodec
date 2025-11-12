"""Compatibility alias for the top-level `models` package under the `tadicodec` namespace.

Enables imports like:
    from tadicodec.models.tts.tadicodec.inference_tadicodec import TaDiCodecPipline
without moving the original source tree.
"""
from __future__ import annotations
import importlib
from types import ModuleType

# Import the existing top-level package
_models: ModuleType = importlib.import_module("models")

# Expose the same search path so subpackages are discoverable under this namespace
__path__ = list(getattr(_models, "__path__", []))  # type: ignore[name-defined]

# Optional: forward attribute access to the underlying package

def __getattr__(name: str):  # pragma: no cover - convenience passthrough
    return getattr(_models, name)
