"""Video catalog, rate overlays, lifecycle, and registry validation."""

import importlib.util
from pathlib import Path

import pytest

from ai_model_registry import VideoEndpoints, load

REPO = Path(__file__).resolve().parents[1]
MODELS = [
    ("kling_4_0", "fal-kling4.0", "premium", "native", range(3, 31), 7, 10, True),
    ("kling_4_0_flash", "fal-kling4.0-flash", "fast", "native", range(3, 21), 7, 10, False),
    ("minimax_h3_max", "fal-minimax-h3-max", "standard", "none", range(5, 16), None, 9, True),
    ("minimax_h3_max_turbo", "fal-minimax-h3-max-turbo", "fast", "none", range(1, 16), None, None, True),
    ("gemini_omni_1_2", "fal-gemini-omni1.2", "standard", "native", range(3, 16), None, 10, True),
    ("flux_3_max", "fal-flux3-max", "premium", "toggle", range(5, 21), None, None, True),
    ("wan_3_0_prime", "fal-wan3.0-prime", "premium", "toggle", range(2, 31), None, None, True),
    ("wan_3_0", "fal-wan3.0", "standard", "toggle", range(2, 31), None, 10, True),
    ("seedance_2_5", "fal-seedance2.5", "premium", "toggle", range(4, 31), None, 30, True),
    ("seedance_2_0", "fal-seedance2.0", "standard", "toggle", range(4, 16), None, 9, True),
    ("happy_horse_1_1", "fal-happyhorse1.1", "standard", "native", range(3, 16), None, 9, False),
    ("kling_o3_standard", "fal-kling3.1", "standard", "toggle", range(3, 16), 3, 4, True),
    ("kling_v3_pro", "fal-kling3.0-pro", "premium", "toggle", range(3, 16), 3, None, True),
    ("ltx_2_5_fast", "fal-ltx2.5-fast", "fast", "toggle", range(6, 21, 2), None, None, True),
    ("flux_3_1_fast", "fal-flux3.1-fast", "fast", "native", range(5, 21), None, 8, True),
    ("happy_wan", "fal-happywan", "standard", "native", range(2, 46), None, 50, True),
    ("ltx_2_3_fast", "fal-ltx2.3-fast", "fast", "toggle", range(6, 21, 2), None, None, False),
]


@pytest.fixture(scope="module")
def registry():
    return load(snapshot_path=REPO / "registry.json")


@pytest.fixture
def validate():
    spec = importlib.util.spec_from_file_location("registry_validate_video", REPO / "scripts" / "validate.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.mark.parametrize(
    "model_id,alias,tier,audio,durations,elements,references,end_frame", MODELS
)
def test_video_model_facts(registry, model_id, alias, tier, audio, durations, elements, references, end_frame):
    model = registry.get(model_id)
    assert model is registry.get(alias) is registry.get(model.api_model_id)
    assert (model.kind, model.provider, model.video_tier, model.audio_mode) == (
        "video_gen", "fal", tier, audio,
    )
    assert model.durations == tuple(durations)
    assert model.supports_end_frame is end_frame
    assert (model.supports_elements, model.max_elements) == (elements is not None, elements)
    assert (model.supports_reference_images, model.max_reference_images) == (
        references is not None, references,
    )
    assert model.status == ("deprecated" if model_id == "ltx_2_3_fast" else "active")
    assert model.pricing.per_second > 0
    assert isinstance(model.video_endpoints, VideoEndpoints)
    assert model.video_endpoints.text_to_video
    assert (model.video_endpoints.image_to_video or model.video_endpoints.text_to_video) == model.api_model_id


def test_video_catalog_order_and_provider(registry):
    assert registry.schema_minor == 5
    assert [model.id for model in registry.models_by_kind("video_gen")] == [row[0] for row in MODELS]
    provider = registry.providers["fal"]
    assert (provider.name, provider.base_url, provider.key_env, provider.pydantic_ai_prefix) == (
        "fal.ai", "https://queue.fal.run", "FAL_KEY", None,
    )


def test_endpoint_specific_capabilities(registry):
    gemini = registry.get("gemini_omni_1_2")
    assert gemini.flf_max_duration == 10
    assert gemini.resolutions == ("360p", "720p", "1080p", "4k")
    assert gemini.aspect_ratios == ("16:9", "9:16")
    assert gemini.video_endpoints.reference_to_video == "google/gemini-omni-flash/v1.2/reference-to-video"
    assert registry.get("minimax_h3_max").resolutions == ("480P", "768P", "1080P")
    assert registry.get("kling_o3_standard").resolutions == ()
    assert registry.get("kling_4_0_flash").video_endpoints.video_edit == "kling/v4/flash/video-to-video"
    assert registry.get("kling_v3_pro").video_endpoints.reference_to_video is None
    assert registry.get("happy_horse_1_1").video_endpoints.video_edit is None


@pytest.mark.parametrize(
    "model_id,condition,rate",
    [
        ("fal-kling3.1", "no_audio", 0.084),
        ("kling_v3_pro", "no_audio", 0.112),
        ("kling_4_0", "resolution_1080p", 0.235),
        ("kling_4_0", "video_edit_720p", 0.094),
        ("kling_4_0", "video_edit_1080p", 0.141),
        ("kling_4_0_flash", "video_edit_720p", 0.063),
        ("ltx_2_5_fast", "unpublished_condition", 0.13),
        ("flux_3_1_fast", "resolution_1440p", 0.26),
        ("flux_3_1_fast", "resolution_4k", 0.39),
        ("happy_wan", "resolution_480p", 0.05),
        ("happy_wan", "resolution_1080p", 0.2),
    ],
)
def test_price_for_video(registry, model_id, condition, rate):
    price = registry.price_for(model_id, conditions=[condition])
    assert price.per_second == rate
    assert price.variants == ()


@pytest.mark.parametrize("model_id", ["ltx_2_3_fast", "fal-ltx2.3-fast"])
def test_deprecated_fast_draft_stays_usable(registry, model_id):
    assert registry.resolve_usable(model_id) == model_id
    assert registry.usable(model_id).id == "ltx_2_3_fast"
    assert registry.resolve(model_id).id == "ltx_2_5_fast"


def video_model(**overrides):
    return {
        "id": "test-video",
        "kind": "video_gen",
        "video_endpoints": {"text_to_video": "test/text-to-video"},
        "durations": [3],
        "audio_mode": "none",
        "video_tier": "fast",
        "pricing": {"per_second": 0},
        **overrides,
    }


@pytest.mark.parametrize(
    "overrides,message",
    [
        ({"video_endpoints": None}, "no video_endpoints"),
        ({"video_endpoints": {"text_to_video": None}}, "no video_endpoints"),
        ({"durations": []}, "no durations"),
        ({"audio_mode": None}, "no audio_mode"),
        ({"video_tier": None}, "no video_tier"),
        ({"pricing": {}}, "must use per_second"),
        ({"pricing": {"per_second": None}}, "must use per_second"),
        ({"pricing": {"per_image": 0.1}}, "must use per_second"),
        ({"pricing": {"per_second": 0, "cached_input_per_1m": 1}}, "must use per_second"),
        ({"pricing": {"per_second": 0, "variants": [{"input_per_1m": 1}]}}, "must use per_second"),
        ({"flf_max_duration": 10}, "requires supports_end_frame"),
        ({"max_elements": 3, "supports_elements": False}, "requires supports_elements"),
        ({"kind": "chat"}, "video-only fields"),
        ({"kind": "image_gen"}, "per_second pricing outside video_gen"),
    ],
)
def test_video_validation_rejects_invalid_models(validate, overrides, message):
    validate.check_video_gen({"models": [video_model(**overrides)]})
    assert any(message in failure for failure in validate.failures)


def test_video_validation_accepts_priced_and_unpriced_models(validate):
    validate.check_video_gen({"models": [
        video_model(flf_max_duration=3, supports_end_frame=True, max_elements=3, supports_elements=True),
        video_model(pricing=None),
        {"id": "chat", "kind": "chat", "video_endpoints": None},
    ]})
    assert validate.failures == []


def test_image_validation_allows_only_shared_aspect_ratios_on_video(validate):
    validate.check_image({"models": [video_model(aspect_ratios=["16:9"])]})
    assert validate.failures == []
    validate.check_image({"models": [
        video_model(image_sizes=["1K"], default_image_size="1K"),
        {"id": "chat", "kind": "chat", "aspect_ratios": ["16:9"]},
    ]})
    assert len(validate.failures) == 2
    assert "image_sizes" in validate.failures[0]
    assert "aspect_ratios" in validate.failures[1]
