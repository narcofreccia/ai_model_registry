"""Centralized AI model registry — facts only (ids, capabilities, USD prices).

    from ai_model_registry import load
    registry = load()
    model = registry.resolve("gpt-4o")          # migrated -> gpt-5.6-terra
    to_call = registry.usable("gpt-image-1.5")  # what to call: migrates only a retired id
"""

from .accessors import Registry
from .loader import OVERRIDE_ENV, STABLE_URL, load
from .types import Model, Pricing, PricingVariant, Provider, RegistryData, VideoEndpoints

__all__ = [
    "load",
    "Registry",
    "RegistryData",
    "Model",
    "Provider",
    "Pricing",
    "PricingVariant",
    "VideoEndpoints",
    "STABLE_URL",
    "OVERRIDE_ENV",
]

__version__ = "0.7.0"
