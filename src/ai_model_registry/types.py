"""Frozen pydantic models mirroring registry.json.

Facts only — no request settings, no routing, no prompts. Consumers keep their
own behavior layer and read these as data.
"""

from __future__ import annotations

import logging
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator

logger = logging.getLogger(__name__)

Kind = Literal["chat", "realtime", "embedding", "image_gen", "decision", "video_gen"]
Status = Literal["active", "deprecated", "retired"]
Reasoning = Literal[
    "adaptive",
    "anthropic_budget",
    "openai_effort",
    "google_budget",
    "openrouter_reasoning",
    "glm_thinking",
    "none",
]

_KNOWN_KINDS = frozenset(["chat", "realtime", "embedding", "image_gen", "decision", "video_gen"])

_KNOWN_REASONING = frozenset(
    ["adaptive", "anthropic_budget", "openai_effort", "google_budget",
     "openrouter_reasoning", "glm_thinking", "none"]
)


class _Frozen(BaseModel):
    model_config = ConfigDict(frozen=True, extra="ignore")


class Provider(_Frozen):
    """Provider facts: where it lives and which env var holds its key."""

    name: str
    base_url: str | None = None
    key_env: str | None = None
    pydantic_ai_prefix: str | None = None


class PricingVariant(_Frozen):
    """A conditional rate (off-peak, batch, long-context, quality tier...).

    ``condition`` is an OPEN vocabulary. Consumers MUST ignore conditions they
    do not recognise and fall back to the base price — a new condition is never
    a breaking change.
    """

    condition: str
    input_per_1m: float | None = None
    output_per_1m: float | None = None
    cached_input_per_1m: float | None = None
    per_image: float | None = None
    per_second: float | None = None
    note: str | None = None


class Pricing(_Frozen):
    """CURRENT USD list price. Historical rates live in git history, not here.

    Four shapes share this model:

    * token (chat/embedding/decision) — ``input_per_1m`` / ``output_per_1m``
      (decision models bill input only, so ``output_per_1m`` is 0)
    * image — ``per_image``
    * video — ``per_second``
    * realtime — ``audio_input_per_1m`` / ``audio_output_per_1m`` /
      ``text_input_per_1m`` / ``text_output_per_1m``, since audio and text
      tokens bill on separate axes

    ``cached_input_per_1m`` is shared by the token and realtime shapes.
    ``variants`` is optional and defaults to empty, so a consumer reading only
    the base fields is never affected by it. Every field is optional: an
    unpublished rate is None, never a guess.
    """

    input_per_1m: float | None = None
    output_per_1m: float | None = None
    cached_input_per_1m: float | None = None
    per_image: float | None = None
    per_second: float | None = None
    # Realtime/audio axis (kind == "realtime").
    audio_input_per_1m: float | None = None
    audio_output_per_1m: float | None = None
    text_input_per_1m: float | None = None
    text_output_per_1m: float | None = None
    cached_audio_input_per_1m: float | None = None
    effective_from: str | None = None
    variants: tuple[PricingVariant, ...] = ()

    @property
    def is_realtime(self) -> bool:
        """True when this carries the realtime (audio + text) rate axes."""
        return (
            self.audio_input_per_1m is not None
            or self.audio_output_per_1m is not None
            or self.text_input_per_1m is not None
            or self.text_output_per_1m is not None
        )

    def variant(self, condition: str) -> PricingVariant | None:
        """The variant for ``condition``, or None when it is not published."""
        for v in self.variants:
            if v.condition == condition:
                return v
        return None


class VideoEndpoints(_Frozen):
    """Provider endpoint ids for the input modes a video model supports."""

    text_to_video: str | None = None
    image_to_video: str | None = None
    reference_to_video: str | None = None
    video_edit: str | None = None


class Model(_Frozen):
    """One catalog entry."""

    id: str
    name: str
    description: str = ""
    provider: str
    # A known Kind, or a kind newer than this adapter (kept verbatim, with a
    # warning) so filtering by the kinds you know keeps working.
    kind: Kind | str = "chat"
    api_model_id: str
    aliases: tuple[str, ...] = ()
    reasoning: Reasoning = "none"
    allows_temperature: bool = True
    responses_api: bool = False
    server_web_tools: bool = False
    vision: bool = False
    needs_pdf_rasterization: bool = False
    max_reference_images: int | None = None
    # Image models (kind == "image_gen", schema_minor 3/5); None when unpublished.
    image_sizes: tuple[str, ...] | None = None
    default_image_size: str | None = None
    aspect_ratios: tuple[str, ...] | None = None
    supports_transparency: bool | None = None
    image_tasks: tuple[str, ...] | None = None
    output_formats: tuple[str, ...] | None = None
    supports_custom_dimensions: bool | None = None
    # Video models (kind == "video_gen", schema_minor 4).
    video_endpoints: VideoEndpoints | None = None
    durations: tuple[int, ...] | None = None
    resolutions: tuple[str, ...] | None = None
    video_tier: Literal["fast", "standard", "premium"] | None = None
    audio_mode: Literal["none", "toggle", "native"] | None = None
    supports_end_frame: bool | None = None
    flf_max_duration: int | None = None
    supports_elements: bool | None = None
    max_elements: int | None = None
    supports_reference_images: bool | None = None
    voices: tuple[str, ...] | None = None
    modalities: tuple[str, ...] | None = None
    # Decision models (kind == "decision"); None elsewhere.
    question_types: tuple[str, ...] | None = None
    max_request_tokens: int | None = None
    max_state_question_tokens: int | None = None
    max_choice_options: int | None = None
    max_score_levels: int | None = None
    status: Status = "active"
    pricing: Pricing | None = None

    @field_validator("kind", mode="before")
    @classmethod
    def _keep_unknown_kind(cls, value: Any) -> Any:
        """A registry newer than this adapter may carry a kind we do not know.
        Keep it verbatim (never recast it as a kind consumers act on) and
        load the rest of the registry instead of failing."""
        if isinstance(value, str) and value not in _KNOWN_KINDS:
            logger.warning(
                "Unknown model kind %r in registry — loaded but not a known "
                "Kind. Upgrade ai-model-registry to use it.",
                value,
            )
        return value

    @field_validator("reasoning", mode="before")
    @classmethod
    def _degrade_unknown_reasoning(cls, value: Any) -> Any:
        """A registry newer than this adapter may carry a reasoning mode we do
        not know. Degrade it to "none" with a warning instead of failing to
        load the whole registry."""
        if isinstance(value, str) and value not in _KNOWN_REASONING:
            logger.warning(
                "Unknown reasoning mode %r in registry — treating as 'none'. "
                "Upgrade ai-model-registry to use it.",
                value,
            )
            return "none"
        return value

    @property
    def supports_reasoning(self) -> bool:
        return self.reasoning != "none"


class RegistryData(_Frozen):
    """The whole registry document. ``accessors.Registry`` adds the lookups."""

    schema_version: int
    schema_minor: int = 0
    generated_at: str
    providers: dict[str, Provider] = Field(default_factory=dict)
    models: tuple[Model, ...] = ()
    migrations: dict[str, str] = Field(default_factory=dict)
