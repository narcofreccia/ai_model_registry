"""Accessors, pricing (incl. variants) and the seeded catalog's shape."""

import json

import pytest

from ai_model_registry import load
from ai_model_registry.accessors import Registry

TIDE_SHARE_CHAT_ORDER = [
    "claude-opus-5",
    "claude-sonnet-5",
    "claude-haiku-4-5",
    "claude-fable-5",
    "gpt-5.6-sol",
    "gpt-5.6-terra",
    "gpt-5.6-luna",
    "gemini-3.1-pro-preview",
    "glm-5.3-flash",
    "moonshotai/kimi-k3",
    "z-ai/glm-5.3-flash",
    "claude-fable-5-1",
    "gpt-6-astra",
    "gemini-3.8-flash",
    "claude-opus-5-5",
    "gpt-6-sol",
    "gpt-6-luna",
    "gpt-6.1-sol",
    "claude-sonnet-5-5",
    "gemini-3.5-flash-lite",
    "claude-haiku-5-5",
    "gemini-3.6-flash",
    "moonshotai/kimi-k3.1-pro",
    "gpt-6.1-terra",
    "deepseek/deepseek-v4-pro-0813",
    "deepseek/deepseek-v4.1-flash-1017",
    "claude-fable-5-2",
    "gemini-4-carbon",
    "gemini-4-hydrogen",
    "gpt-6.2-sol",
    "gpt-6.2-astra",
    "tencent/hy4",
    "tencent/hy4-flash",
    "qwen/qwen4-max",
    "meta/muse-ember",
    "glm-5.3-flashx",
    "z-ai/glm-5.3-flashx",
    "gemini-4-neon",
    "gpt-6.3-astra",
    "glm-5.4",
    "z-ai/glm-5.4",
    "meta/muse-ember-1.1",
    "qwen/qwen4-35b-a3b",
]


@pytest.fixture(scope="module")
def registry():
    return load()


def test_active_chat_models_keep_tide_share_order(registry):
    active = [m.id for m in registry.models_by_kind("chat") if m.status == "active"]
    assert active == TIDE_SHARE_CHAT_ORDER


def test_models_by_kind_and_provider(registry):
    by_kind = registry.models_by_kind()
    assert set(by_kind) == {"chat", "embedding", "image_gen", "realtime", "decision", "video_gen"}
    assert len(registry.models_by_kind("embedding")) == 6
    assert [m.id for m in registry.models_by_provider("zai")] == ["glm-5.3-flash", "glm-5.3-flashx", "glm-5.4"]
    assert "anthropic" in registry.models_by_provider()


def test_get_by_id_alias_and_api_model_id(registry):
    assert registry.get("google_imagen_pro").id == "google_imagen_pro"
    assert registry.get("google/nano-banana-pro").id == "google_imagen_pro"
    assert registry.get("gemini-3-pro-image").id == "google_imagen_pro"
    assert registry.get("claude-sonnet-4-6-20250627").id == "claude-sonnet-4-6"
    assert registry.get("nope-not-a-model") is None


def test_every_provider_reference_resolves(registry):
    for model in registry.models:
        assert model.provider in registry.providers


def test_capability_facts_survive_the_round_trip(registry):
    opus = registry.get("claude-opus-5")
    assert (opus.reasoning, opus.allows_temperature, opus.server_web_tools) == (
        "adaptive", False, True,
    )
    sol = registry.get("gpt-5.6-sol")
    assert sol.responses_api is True
    assert sol.needs_pdf_rasterization is False  # gpt-5* ingests PDFs natively
    assert registry.get("gpt-4o").needs_pdf_rasterization is True
    assert registry.get("openai_gpt_image_2").max_reference_images == 16


def test_unknown_reasoning_mode_degrades_to_none(registry, caplog):
    data = json.loads(registry.model_dump_json())
    data["models"][0]["reasoning"] = "telepathy_2029"
    with caplog.at_level("WARNING"):
        degraded = Registry.model_validate(data)
    assert degraded.models[0].reasoning == "none"
    assert "telepathy_2029" in caplog.text


# --- pricing ---------------------------------------------------------------
def test_get_price_returns_base_price(registry):
    price = registry.get_price("claude-opus-5")
    assert (price.input_per_1m, price.output_per_1m) == (5.0, 25.0)
    assert registry.get_price("openai_gpt_image_2") is None  # no per-image figure -> null


def test_get_price_applies_migrations(registry):
    assert registry.get_price("gpt-5.4") == registry.get_price("gpt-5.4")
    # a stale id resolves through the chain to the successor's price
    assert registry.get_price("gpt-5.2-codex") == registry.get_price("gpt-5.6-terra")


def test_cached_input_price_is_a_base_field(registry):
    assert registry.get_price("glm-5.3-flash").cached_input_per_1m == 0.03


def test_variants_default_to_empty(registry):
    assert registry.get_price("claude-opus-5").variants == ()


def test_variants_load_and_do_not_disturb_base_readers(registry):
    """A model carrying conditional rates still reads as a plain base price."""
    data = json.loads(registry.model_dump_json())
    target = next(m for m in data["models"] if m["id"] == "deepseek/deepseek-v4-pro-0813")
    target["pricing"] = {
        "input_per_1m": 1.0,
        "output_per_1m": 2.0,
        "effective_from": "2026-08-01",
        "variants": [
            {"condition": "off_peak", "input_per_1m": 0.5, "output_per_1m": 1.0,
             "note": "16:30-00:30 UTC"},
            {"condition": "some_future_condition_we_do_not_know", "input_per_1m": 0.1},
        ],
    }
    loaded = Registry.model_validate(data)
    price = loaded.get_price("deepseek/deepseek-v4-pro-0813")

    # a consumer reading only base fields is unaffected by the variants
    assert (price.input_per_1m, price.output_per_1m) == (1.0, 2.0)
    assert price.effective_from == "2026-08-01"
    # variants are available to consumers that want them, unknown ones included
    assert len(price.variants) == 2
    assert price.variant("off_peak").input_per_1m == 0.5
    assert price.variant("batch") is None


# --- realtime kind ---------------------------------------------------------
REALTIME_IDS = [
    "gpt-realtime-2.1",
    "gpt-realtime-2.1-mini",
    "gpt-realtime-2",
    "gpt-realtime-1.5",
    "gpt-audio-1.5",
    "gpt-4o-realtime-preview",
    "gpt-4o-mini-realtime-preview",
    "gemini-3.1-flash-live-preview",
    "gemini-3.8-live",
    "gemini-3.8-live-extended-thinking",
    "gemini-4-live",
    "gemini-live-2.5-flash-native-audio",
    "gemini-2.5-flash-native-audio-preview-12-2025",
    "gemini-2.5-flash-native-audio-preview-09-2025",
]


def test_realtime_models_are_all_present(registry):
    assert [m.id for m in registry.models_by_kind("realtime")] == REALTIME_IDS


def test_realtime_models_carry_voices_and_modalities(registry):
    for model_id in REALTIME_IDS:
        model = registry.get(model_id)
        assert model.voices, f"{model_id} has no voices"
        assert model.modalities, f"{model_id} has no modalities"
    openai_model = registry.get("gpt-realtime-2.1")
    assert len(openai_model.voices) == 12
    assert "coral" in openai_model.voices
    assert openai_model.modalities == ("text", "audio")
    google_model = registry.get("gemini-3.1-flash-live-preview")
    assert len(google_model.voices) == 30
    assert "Puck" in google_model.voices
    assert google_model.modalities == ("AUDIO",)


def test_realtime_pricing_reads_on_the_audio_text_axes(registry):
    price = registry.get_price("gpt-realtime-2.1")
    assert price.is_realtime
    assert (price.audio_input_per_1m, price.audio_output_per_1m) == (32.0, 64.0)
    assert (price.text_input_per_1m, price.text_output_per_1m) == (4.0, 24.0)
    assert price.cached_input_per_1m == 0.4
    assert price.cached_audio_input_per_1m is None
    # the chat axis stays empty, so a chat-only reader sees "no price" fields
    assert (price.input_per_1m, price.output_per_1m, price.per_image) == (None, None, None)


def test_chat_pricing_is_not_flagged_realtime(registry):
    assert registry.get_price("claude-opus-5").is_realtime is False


def test_realtime_migrations_chain_to_the_flagship(registry):
    assert registry.resolve_migration("gpt-realtime-1.5") == "gpt-realtime-2.1"
    assert registry.resolve_migration("gpt-4o-realtime-preview") == "gpt-realtime-2.1"
    # the retired mini preview stays in the mini tier (v0.5.4)
    assert registry.resolve_migration("gpt-4o-mini-realtime-preview") == "gpt-realtime-2.1-mini"
    # Google names gemini-3.8-live as the replacement for both Live previews
    for preview in (
        "gemini-2.5-flash-native-audio-preview-09-2025",
        "gemini-2.5-flash-native-audio-preview-12-2025",
        "gemini-3.1-flash-live-preview",
    ):
        assert registry.resolve_migration(preview) == "gemini-3.8-live"


def test_deprecated_realtime_ids_stay_callable_verbatim(registry):
    """House rule: deprecated = still callable. The entry (and its own price)
    must survive lookup without being replaced by the migration target."""
    for model_id in ("gpt-realtime-2", "gpt-realtime-1.5"):
        model = registry.get(model_id)
        assert model.id == model_id
        assert model.status == "deprecated"
    # shut down 2026-05-07: the entry survives as retired, still with its own price
    assert registry.get("gpt-4o-realtime-preview").status == "retired"
    # NOTE: get_price() migrates first (registry-wide behavior), so a deprecated
    # id reads the SUCCESSOR's rates. A biller charging a deprecated id verbatim
    # must read `registry.get(id).pricing` instead — these differ here.
    assert registry.get("gpt-realtime-1.5").pricing.text_output_per_1m == 16.0
    assert registry.get_price("gpt-realtime-1.5").text_output_per_1m == 24.0
    assert registry.get("gpt-4o-mini-realtime-preview").pricing.audio_input_per_1m == 10.0


def test_price_for_without_context_is_the_base_rate(registry):
    price = registry.price_for("claude-haiku-5-5")
    assert (price.input_per_1m, price.output_per_1m, price.cached_input_per_1m) == (0.1, 0.5, 0.01)
    assert price.variants == ()


def test_price_for_applies_the_long_context_card_per_request(registry):
    under = registry.price_for("claude-haiku-5-5", input_tokens=100_000)
    over = registry.price_for("claude-haiku-5-5", input_tokens=100_001)
    assert under.input_per_1m == 0.1
    assert (over.input_per_1m, over.output_per_1m, over.cached_input_per_1m) == (0.5, 2.5, 0.05)
    gpt = registry.price_for("gpt-6.1-sol", input_tokens=300_000)
    assert (gpt.input_per_1m, gpt.output_per_1m, gpt.cached_input_per_1m) == (4.0, 15.0, 0.2)


def test_price_for_named_conditions_and_unknown_ones(registry):
    assert registry.price_for("google_imagen_flash_2_1").per_image == 0.0336
    assert registry.price_for("google_imagen_flash_2_1", conditions=["image_size_4k"]).per_image == 0.113
    assert registry.price_for("google_imagen_flash_2_1", conditions=["no_such_tier"]).per_image == 0.0336
    # deprecated 2026-10-06: price_for migrates to Nano Banana 2.1, the verbatim rate stays on the entry
    assert registry.price_for("google_imagen_flash").per_image == 0.0336
    assert registry.get("google_imagen_flash").pricing.per_image == 0.067
    assert registry.price_for("not-a-model") is None


def test_image_capability_fields(registry):
    flash = registry.get("google_imagen_flash")
    assert flash.image_sizes == ("512", "1K", "2K", "4K")
    assert flash.default_image_size == "1K"
    assert "8:1" in flash.aspect_ratios
    lite = registry.get("google_imagen_flash_lite")
    assert lite.image_sizes == ("1K",)
    assert "4:1" not in registry.get("google_imagen_pro").aspect_ratios
    # unpublished stays None, never a guess
    assert registry.get("openai_gpt_image_2").image_sizes is None


def test_old_snapshots_without_the_new_fields_still_load(registry):
    """Adapter tolerance in the other direction: a pre-realtime registry has no
    `modalities` and no `schema_minor`."""
    data = json.loads(registry.model_dump_json())
    data.pop("schema_minor", None)
    data["models"] = [m for m in data["models"] if m["kind"] != "realtime"]
    for model in data["models"]:
        model.pop("modalities", None)
    loaded = Registry.model_validate(data)
    assert loaded.schema_minor == 0
    assert loaded.models[0].modalities is None
    assert loaded.models_by_kind("realtime") == []


# --- 2026-10-26 refresh ------------------------------------------------------
def test_gpt_6_1_terra_long_context_card(registry):
    assert registry.get_price("gpt-6.1-terra").output_per_1m == 5.0
    over = registry.price_for("gpt-6.1-terra", input_tokens=300_000)
    assert (over.input_per_1m, over.output_per_1m, over.cached_input_per_1m) == (2.0, 7.5, 0.1)


def test_gemini_3_1_pro_preview_is_priced_with_a_200k_card(registry):
    assert registry.get_price("gemini-3.1-pro-preview").input_per_1m == 2.0
    assert registry.price_for("gemini-3.1-pro-preview", input_tokens=250_000).input_per_1m == 4.0


def test_gpt_audio_1_5_has_no_cached_rate(registry):
    price = registry.get_price("gpt-audio-1.5")
    assert (price.text_input_per_1m, price.text_output_per_1m) == (2.5, 10.0)
    assert price.cached_input_per_1m is None


def test_openrouter_entries_carry_first_party_rates(registry):
    assert registry.get("moonshotai/kimi-k3").vision is True
    assert registry.get_price("moonshotai/kimi-k3").input_per_1m == 3.0
    assert registry.get_price("moonshotai/kimi-k3.1-pro").output_per_1m == 10.0
    assert registry.get_price("z-ai/glm-5.3-flash").cached_input_per_1m == 0.03


def test_google_successors_migrate(registry):
    assert registry.resolve("gemini-3.5-flash").id == "gemini-3.6-flash"
    assert registry.resolve("deepseek/deepseek-v4-pro").id == "deepseek/deepseek-v4-pro-0813"
    assert registry.get_price("deepseek/deepseek-v4-pro-0813").variant("off_peak").input_per_1m == 0.66


# --- 2026-11-18 refresh ------------------------------------------------------
def test_2026_11_18_newcomers_are_priced(registry):
    assert registry.get_price("claude-fable-5-2").cached_input_per_1m == 0.2
    astra = registry.price_for("gpt-6.2-astra", input_tokens=300_000)
    assert (astra.input_per_1m, astra.output_per_1m, astra.cached_input_per_1m) == (16.0, 60.0, 0.8)
    carbon = registry.get_price("gemini-4-carbon")
    assert (carbon.input_per_1m, carbon.output_per_1m, carbon.cached_input_per_1m) == (4.0, 20.0, 0.2)
    assert carbon.effective_from == "2026-12-01"
    hy4 = registry.get_price("tencent/hy4")
    assert (hy4.input_per_1m, hy4.output_per_1m) == (0.417, 1.2505)
    assert hy4.variant("from_2027-01-01").input_per_1m == 0.834
    qwen = registry.get_price("qwen/qwen4-max")
    assert (qwen.input_per_1m, qwen.output_per_1m, qwen.cached_input_per_1m) == (1.425, 4.275, 0.07125)
    assert registry.get_price("glm-5.3-flashx").output_per_1m == 1.25
    assert registry.get_price("z-ai/glm-5.3-flashx").cached_input_per_1m == 0.075


def test_gpt_image_2_stays_active_until_consumers_have_2_6(registry):
    # OpenAI shuts gpt-image-2 down 2027-02-10. Deprecating it chains every retired image
    # id on to 2.6 Sunburst, which broke consumers without a 2.6 mapping (v0.5.3 -> v0.5.4).
    assert registry.get("openai_gpt_image_2").status == "active"
    assert "openai_gpt_image_2" not in registry.migrations
    for old in ("gpt-image-1.5", "openai/gpt-image-1.5", "gpt-image-1", "dall-e-3"):
        assert registry.resolve_migration(old) == "openai_gpt_image_2"


# --- 2026-12-12 refresh (schema_minor 5) ------------------------------------
def test_nano_banana_3_capabilities_and_pricing(registry):
    nb3 = registry.get("google_imagen_3")
    assert nb3 is registry.get("nano-banana-3") is registry.get("gemini-nano-banana-3")
    assert nb3.image_sizes == ("1K", "2K", "4K", "8K")
    assert nb3.default_image_size == "1K"
    assert nb3.supports_transparency is True
    assert nb3.supports_custom_dimensions is True
    assert nb3.output_formats == ("png", "svg")
    assert {"generate", "edit", "upscale", "layer_decomposition", "svg_layering", "mask_edit"} == set(
        nb3.image_tasks
    )
    assert registry.price_for("google_imagen_3").per_image == 0.0336
    assert registry.price_for("google_imagen_3", conditions=["image_size_8k"]).per_image == 0.3402
    # older image models leave schema_minor 5 capability fields None when unpublished
    assert registry.get("google_imagen_flash_2_1").supports_transparency is None
    assert registry.get("google_imagen_flash_2_1").image_tasks is None


def test_2026_12_12_newcomers_prices_and_retirements(registry):
    astra = registry.get("gpt-6.3-astra")
    assert (astra.responses_api, astra.allows_temperature, astra.vision) == (True, False, True)
    assert registry.get_price("gpt-6.3-astra").input_per_1m == 8.0
    astra_long = registry.price_for("gpt-6.3-astra", input_tokens=300_000)
    assert (astra_long.input_per_1m, astra_long.output_per_1m, astra_long.cached_input_per_1m) == (
        16.0, 60.0, 0.8,
    )
    assert registry.get_price("glm-5.4").output_per_1m == 4.4
    assert registry.get_price("z-ai/glm-5.4").cached_input_per_1m == 0.26
    assert registry.get_price("meta/muse-ember-1.1").input_per_1m == 0.07
    assert registry.get_price("qwen/qwen4-35b-a3b").output_per_1m == 0.36
    live4 = registry.get("gemini-4-live")
    assert live4.kind == "realtime" and live4.vision is True
    assert (live4.pricing.audio_input_per_1m, live4.pricing.audio_output_per_1m) == (3.0, 12.0)

    # scheduled price rollovers & deprecation
    assert registry.get("gemini-4-argon").status == "deprecated"
    assert registry.resolve_migration("gemini-4-argon") == "gemini-4-carbon"
    assert registry.get("gemini-4-argon").pricing.input_per_1m == 4.0
    hy4_flash = registry.get_price("tencent/hy4-flash")
    assert (hy4_flash.input_per_1m, hy4_flash.output_per_1m, hy4_flash.cached_input_per_1m) == (
        0.07, 0.281, 0.003,
    )

    # passed shutdown dates -> retired
    for mid in (
        "claude-sonnet-4-5",
        "claude-sonnet-4-5-thinking",
        "gpt-image-1-mini",
        "gpt-5",
        "gpt-5-mini",
        "gpt-5-nano",
        "o3",
    ):
        assert registry.get(mid).status == "retired", mid
        assert registry.usable(mid).status != "retired", mid
