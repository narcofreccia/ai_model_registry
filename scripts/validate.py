#!/usr/bin/env python3
"""Validate registry.json: schema + the invariants consumers rely on.

Run from anywhere:  python3 scripts/validate.py
Exit code 0 = green, 1 = one or more failures (all reported, not just the first).
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
REGISTRY_PATH = REPO / "registry.json"
SCHEMA_PATH = REPO / "schema" / "registry.schema.json"
STABLE_REF = "stable"

failures: list[str] = []
notes: list[str] = []


def fail(message: str) -> None:
    failures.append(message)


# ---------------------------------------------------------------------------
# 1. schema
# ---------------------------------------------------------------------------
def check_schema(registry: dict) -> None:
    try:
        import jsonschema
    except ImportError:
        fail("jsonschema is not installed (pip install jsonschema)")
        return
    schema = json.loads(SCHEMA_PATH.read_text())
    validator = jsonschema.Draft202012Validator(schema)
    for error in sorted(validator.iter_errors(registry), key=lambda e: list(e.path)):
        location = "/".join(str(p) for p in error.path) or "<root>"
        fail(f"schema: {location}: {error.message}")


# ---------------------------------------------------------------------------
# 2. uniqueness of ids / aliases / api_model_ids
# ---------------------------------------------------------------------------
def check_uniqueness(models: list[dict]) -> None:
    ids: dict[str, int] = {}
    for model in models:
        model_id = model.get("id", "")
        if model_id in ids:
            fail(f"duplicate model id: {model_id!r}")
        ids[model_id] = 1

    seen_aliases: dict[str, str] = {}
    for model in models:
        for alias in model.get("aliases", []):
            if alias in ids:
                fail(f"alias {alias!r} (on {model['id']!r}) collides with a model id")
            if alias in seen_aliases:
                fail(
                    f"duplicate alias {alias!r}: on {seen_aliases[alias]!r} "
                    f"and {model['id']!r}"
                )
            seen_aliases[alias] = model["id"]

    seen_api: dict[str, str] = {}
    for model in models:
        api_id = model.get("api_model_id", "")
        if api_id in seen_api:
            fail(
                f"duplicate api_model_id {api_id!r}: on {seen_api[api_id]!r} "
                f"and {model['id']!r}"
            )
        seen_api[api_id] = model["id"]


# ---------------------------------------------------------------------------
# 3. provider references
# ---------------------------------------------------------------------------
def check_providers(registry: dict) -> None:
    providers = set(registry.get("providers", {}))
    for model in registry.get("models", []):
        if model.get("provider") not in providers:
            fail(
                f"model {model.get('id')!r} references unknown provider "
                f"{model.get('provider')!r}"
            )


# ---------------------------------------------------------------------------
# 4. migrations: chained, cycle-safe, terminating at a real model id
# ---------------------------------------------------------------------------
def resolve(migrations: dict[str, str], model_id: str) -> tuple[str, bool]:
    """Chained resolution. Returns (final_id, hit_cycle)."""
    seen: set[str] = set()
    current = model_id
    while current in migrations:
        if current in seen:
            return current, True
        seen.add(current)
        current = migrations[current]
    return current, False


def check_migrations(registry: dict) -> None:
    migrations: dict[str, str] = registry.get("migrations", {})
    ids = {m.get("id") for m in registry.get("models", [])}
    for old in migrations:
        final, cycle = resolve(migrations, old)
        if cycle:
            fail(f"migration cycle reached from {old!r} (loops at {final!r})")
            continue
        if final not in ids:
            fail(f"migration {old!r} resolves to {final!r}, which is not a model id")


# ---------------------------------------------------------------------------
# 5. lifecycle: retired/deprecated ids need a migration
# ---------------------------------------------------------------------------
def check_lifecycle(registry: dict) -> None:
    migrations = registry.get("migrations", {})
    for model in registry.get("models", []):
        if model.get("status") in {"deprecated", "retired"} and model["id"] not in migrations:
            fail(
                f"model {model['id']!r} is {model['status']} but has no migrations "
                f"entry — old saved ids would dead-end"
            )


# ---------------------------------------------------------------------------
# 6. realtime models: pricing shape + voices
# ---------------------------------------------------------------------------
# Rate keys only the realtime shape has. `cached_input_per_1m` is deliberately
# absent: the chat shape carries it too.
_REALTIME_RATE_KEYS = {
    "audio_input_per_1m",
    "audio_output_per_1m",
    "text_input_per_1m",
    "text_output_per_1m",
    "cached_audio_input_per_1m",
}
_TOKEN_RATE_KEYS = {"input_per_1m", "output_per_1m"}


def check_realtime(registry: dict) -> None:
    for model in registry.get("models", []):
        model_id = model.get("id")
        is_realtime = model.get("kind") == "realtime"
        pricing = model.get("pricing") or {}
        keys = set(pricing)

        if is_realtime:
            voices = model.get("voices")
            if not voices:
                fail(
                    f"realtime model {model_id!r} has no voices — every realtime "
                    f"model must list the voice ids callers can pick"
                )
            if pricing and not (keys & _REALTIME_RATE_KEYS):
                fail(
                    f"realtime model {model_id!r} is priced on the chat/image axis "
                    f"({sorted(keys)}) — use the realtime shape (audio_*/text_* per 1M)"
                )
            if keys & _TOKEN_RATE_KEYS or "per_image" in keys:
                fail(
                    f"realtime model {model_id!r} mixes chat/image rate keys into "
                    f"realtime pricing: {sorted(keys & (_TOKEN_RATE_KEYS | {'per_image'}))}"
                )
        elif keys & _REALTIME_RATE_KEYS:
            fail(
                f"model {model_id!r} (kind {model.get('kind')!r}) carries realtime "
                f"rate keys {sorted(keys & _REALTIME_RATE_KEYS)} — only kind "
                f"'realtime' prices the audio/text axes"
            )


# ---------------------------------------------------------------------------
# 7. decision models: question types + token pricing shape
# ---------------------------------------------------------------------------
_DECISION_FIELDS = (
    "question_types",
    "max_request_tokens",
    "max_state_question_tokens",
    "max_choice_options",
    "max_score_levels",
)


def check_decision(registry: dict) -> None:
    for model in registry.get("models", []):
        model_id = model.get("id")
        pricing = model.get("pricing") or {}
        keys = set(pricing)
        if model.get("kind") == "decision":
            if not model.get("question_types"):
                fail(
                    f"decision model {model_id!r} has no question_types — list the "
                    f"question type tokens the API accepts"
                )
            if pricing and not keys & _TOKEN_RATE_KEYS:
                fail(
                    f"decision model {model_id!r} is not priced on the token shape "
                    f"({sorted(keys)}) — use input_per_1m / output_per_1m"
                )
        else:
            stray = [f for f in _DECISION_FIELDS if model.get(f) is not None]
            if stray:
                fail(
                    f"model {model_id!r} (kind {model.get('kind')!r}) carries "
                    f"decision-only fields {stray}"
                )


# ---------------------------------------------------------------------------
# 8. diff vs the published `stable` registry
# ---------------------------------------------------------------------------
def check_against_stable(registry: dict) -> None:
    try:
        published = subprocess.run(
            ["git", "show", f"{STABLE_REF}:registry.json"],
            cwd=REPO,
            capture_output=True,
            check=True,
        ).stdout
    except (subprocess.CalledProcessError, FileNotFoundError):
        notes.append(
            f"no `{STABLE_REF}` ref yet — skipping the removed-model check "
            f"(expected before the first promotion)"
        )
        return

    try:
        old = json.loads(published)
    except json.JSONDecodeError as exc:
        fail(f"{STABLE_REF}:registry.json is not valid JSON: {exc}")
        return

    old_ids = {m.get("id") for m in old.get("models", [])}
    new_ids = {m.get("id") for m in registry.get("models", [])}
    migrations = registry.get("migrations", {})
    for removed in sorted(old_ids - new_ids):
        if removed not in migrations:
            fail(
                f"model {removed!r} was removed since `{STABLE_REF}` without a "
                f"migrations entry — consumers with that id saved would break"
            )


# ---------------------------------------------------------------------------
# 7b. image models: size / aspect-ratio capability fields
# ---------------------------------------------------------------------------
_IMAGE_FIELDS = (
    "image_sizes",
    "default_image_size",
    "supports_transparency",
    "image_tasks",
    "output_formats",
    "supports_custom_dimensions",
)


def check_image(registry: dict) -> None:
    for model in registry.get("models", []):
        model_id = model.get("id")
        kind = model.get("kind")
        if kind != "image_gen":
            stray = [f for f in _IMAGE_FIELDS if model.get(f) is not None]
            if kind != "video_gen" and model.get("aspect_ratios") is not None:
                stray.append("aspect_ratios")
            if stray:
                fail(
                    f"model {model_id!r} (kind {model.get('kind')!r}) carries "
                    f"image-only fields {stray}"
                )
            continue
        sizes = model.get("image_sizes")
        default = model.get("default_image_size")
        if default is not None and (not sizes or default not in sizes):
            fail(
                f"image model {model_id!r}: default_image_size {default!r} is not "
                f"one of image_sizes {sizes!r}"
            )
        if sizes is not None and not sizes:
            fail(f"image model {model_id!r}: image_sizes is empty — use null when unpublished")
        ratios = model.get("aspect_ratios")
        if ratios is not None and not ratios:
            fail(f"image model {model_id!r}: aspect_ratios is empty — use null when unpublished")
        for list_field in ("image_tasks", "output_formats"):
            val = model.get(list_field)
            if val is not None and not val:
                fail(f"image model {model_id!r}: {list_field} is empty — use null when unpublished")


# 9. video models: endpoint and capability fields + per-second pricing
_VIDEO_FIELDS = (
    "video_endpoints",
    "durations",
    "resolutions",
    "video_tier",
    "audio_mode",
    "supports_end_frame",
    "flf_max_duration",
    "supports_elements",
    "max_elements",
    "supports_reference_images",
)
_VIDEO_ENDPOINT_FIELDS = ("text_to_video", "image_to_video", "reference_to_video", "video_edit")
_NON_VIDEO_RATE_KEYS = _TOKEN_RATE_KEYS | _REALTIME_RATE_KEYS | {
    "per_image", "cached_input_per_1m"
}


def check_video_gen(registry: dict) -> None:
    for model in registry.get("models", []):
        model_id = model.get("id")
        pricing = model.get("pricing")
        rates = pricing if isinstance(pricing, dict) else {}
        rate_keys = set(rates)
        variants = rates.get("variants")
        if isinstance(variants, list):
            for variant in variants:
                if isinstance(variant, dict):
                    rate_keys.update(variant)
        if model.get("kind") != "video_gen":
            stray = [field for field in _VIDEO_FIELDS if model.get(field) is not None]
            if stray:
                fail(f"model {model_id!r} carries video-only fields {stray}")
            if "per_second" in rate_keys:
                fail(f"model {model_id!r} carries per_second pricing outside video_gen")
            continue

        endpoints = model.get("video_endpoints")
        if not isinstance(endpoints, dict) or not any(
            endpoints.get(field) for field in _VIDEO_ENDPOINT_FIELDS
        ):
            fail(f"video model {model_id!r} has no video_endpoints")
        for field in ("durations", "audio_mode", "video_tier"):
            if not model.get(field):
                fail(f"video model {model_id!r} has no {field}")

        if pricing is not None and (
            rates.get("per_second") is None or rate_keys & _NON_VIDEO_RATE_KEYS
        ):
            fail(f"video model {model_id!r} must use per_second pricing")

        for limit, support in (
            ("flf_max_duration", "supports_end_frame"),
            ("max_elements", "supports_elements"),
        ):
            if model.get(limit) is not None and model.get(support) is not True:
                fail(f"video model {model_id!r}: {limit} requires {support}")


def main() -> int:
    try:
        registry = json.loads(REGISTRY_PATH.read_text())
    except Exception as exc:
        print(f"FAIL  cannot read {REGISTRY_PATH}: {exc}")
        return 1

    check_schema(registry)
    models = registry.get("models", [])
    if isinstance(models, list):
        check_uniqueness(models)
    check_providers(registry)
    check_migrations(registry)
    check_lifecycle(registry)
    check_realtime(registry)
    check_decision(registry)
    check_image(registry)
    check_video_gen(registry)
    check_against_stable(registry)

    for note in notes:
        print(f"note  {note}")

    if failures:
        for failure in failures:
            print(f"FAIL  {failure}")
        print(f"\n{len(failures)} problem(s) in registry.json")
        return 1

    kinds: dict[str, int] = {}
    for model in models:
        kinds[model.get("kind", "?")] = kinds.get(model.get("kind", "?"), 0) + 1
    priced = sum(1 for m in models if m.get("pricing"))
    print(
        f"OK    {len(models)} models ("
        + ", ".join(f"{k}: {v}" for k, v in sorted(kinds.items()))
        + f"), {len(registry.get('migrations', {}))} migrations, "
        f"{priced} priced / {len(models) - priced} unpriced, "
        f"{len(registry.get('providers', {}))} providers"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
