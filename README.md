# ai_model_registry

One place for AI model **facts**: ids, providers, capabilities, current USD list prices,
lifecycle status, and id migrations. No behavior — request settings, routing, prompts and
per-app overlays stay in the consuming app.

Maintainer checklists (adding a model, changing a price, deprecating, promoting `stable`)
live in [MAINTAINING.md](MAINTAINING.md).

## What's in it

| | |
|---|---|
| `registry.json` | the single artifact consumers read (the whole contract) |
| `schema/registry.schema.json` | JSON Schema draft 2020-12 |
| `scripts/validate.py` | schema + invariant checks (CI gate) |
| `scripts/release.py` | tag + promote to `stable` with every safety check, migration impact report and consumer contract gate ([MAINTAINING.md](MAINTAINING.md)) |
| `scripts/consumers.py`, `scripts/update_consumers.py` | which repos pin this package; move them all to one commit |
| `src/ai_model_registry/` | optional Python adapter (`pip install`-able) |

## Consuming

### Option A — raw URL (any language)

```
https://raw.githubusercontent.com/narcofreccia/ai_model_registry/stable/registry.json
```

`stable` is a force-moved tag, advanced only by the CI *promote* job after validation.
Anything on `main` may be mid-edit; always read `stable`.

### Option B — Python adapter

```bash
# Heroku requirements.txt (re-resolved on every deploy)
ai-model-registry @ git+https://github.com/narcofreccia/ai_model_registry.git@stable

# reproducible builds (PyInstaller/desktop): pin the SHA instead of the tag
ai-model-registry @ git+https://github.com/narcofreccia/ai_model_registry.git@<40-char-sha>
```

```python
from ai_model_registry import load

registry = load(cache_dir="/tmp/model_registry", fetch=True)   # offline-safe
model = registry.usable("gpt-image-1.5")          # what to call now: retired -> openai_gpt_image_2
print(model.api_model_id, model.responses_api)    # what to send, how to send it
latest = registry.resolve("gpt-4o")               # latest successor -> gpt-5.6-terra
price = registry.get_price("claude-opus-5")       # -> $5 / $25 per 1M
chat = [m for m in registry.models_by_kind("chat") if m.status == "active"]
```

### `load()` precedence

`load(snapshot_path=None, cache_dir=None, fetch=False, url=STABLE_URL)` tries, in order:

1. **fetch** — the raw `stable` URL, 5s timeout (only when `fetch=True`); a success also
   rewrites `cache_dir/registry.json` as the new last-good copy
2. **cache** — `cache_dir/registry.json`
3. **snapshot** — the `snapshot_path` file you vendored in your app
4. **packaged** — the `registry.json` shipped inside this library

A failed fetch, an unreachable network or a corrupt file is logged and skipped, never
raised, as long as a fallback remains. Only a total failure of all four raises.

**Override (adapter 0.6.0+):** when the environment variable `AI_MODEL_REGISTRY_FILE`
(`ai_model_registry.OVERRIDE_ENV`) is set to a non-empty path, `load()` reads exactly that
file whatever its arguments say: no fetch, no cache read or write, no fallback; a missing or
invalid file raises `RuntimeError`. The release gate uses it to run each consumer's contract
test against a candidate registry; tooling detects support with
`hasattr(ai_model_registry, "OVERRIDE_ENV")`.

### Registry API

| call | returns |
|---|---|
| `.providers` / `.models` / `.migrations` | raw data |
| `.get(id)` | model by id → alias → `api_model_id` (no migration applied) |
| `.resolve_migration(id)` | latest successor id: the chain followed to its end, whatever the hops' status (cycle-safe) |
| `.resolve(id)` | `get(resolve_migration(id))` |
| `.resolve_usable(id)` | the id to **call** now: an active/deprecated id as given; a retired or unknown id steps along the chain to the first non-retired model (cycle-safe) |
| `.usable(id)` | `get(resolve_usable(id))` |
| `.models_by_kind(kind=None)` / `.models_by_provider(p=None)` | list, or dict of all |
| `.get_price(id)` | current base `Pricing`, or `None` when unpriced |
| `.price_for(id, input_tokens=None, conditions=())` | the rate for ONE request: base + the applicable `long_context_gt_<N>k` card + any named variants (e.g. `image_size_4k`); `None` when unpriced |

### Model kinds and their pricing shapes

| `kind` | pricing fields |
|---|---|
| `chat`, `embedding` | `input_per_1m`, `output_per_1m`, `cached_input_per_1m` |
| `decision` | token shape: `input_per_1m`, `output_per_1m` (`0` when output is free) |
| `image_gen` | `per_image` (the default-size price; other sizes as `image_size_*` variants) |
| `video_gen` (schema_minor 4) | `per_second` (default-resolution list price with audio when available, plus conditional rates) |
| `realtime` | `audio_input_per_1m`, `audio_output_per_1m`, `text_input_per_1m`, `text_output_per_1m`, `cached_input_per_1m` (+ optional `cached_audio_input_per_1m`) |

`Pricing` is one Python class with every field optional, so reading the wrong shape yields
`None`, never an exception; `Pricing.is_realtime` tells the realtime shape apart. Realtime
models also carry `voices` (the voice ids the provider accepts) and `modalities` (the
session modality tokens, spelled as the API wants them: OpenAI `["text","audio"]`, Google
Live `["AUDIO"]`).

`decision` models (schema_minor 2) answer typed questions about a `state` and never
generate text; TypeSafe's Jev is the first. They are not chat models: call them through
the provider's decision endpoint (or pydantic-ai's `typesafe:` prefix), never a chat path.
They carry `question_types` (TypeSafe: `noul` yes/no → probability, `choice` → key +
confidence + per-option probabilities, `score` → probability-weighted level),
`max_request_tokens` (state + all questions), `max_state_question_tokens` (state + the
longest question), `max_choice_options` and `max_score_levels`. These fields are `null`
on every other kind.

`image_gen` models (schema_minor 3/5) may carry `image_sizes` (size tokens spelled as the
API wants them, e.g. Gemini `["512","1K","2K","4K","8K"]`), `default_image_size`,
`aspect_ratios`, and (schema_minor 5) `supports_transparency`, `image_tasks` (open
vocabulary, e.g. `["generate","edit","upscale","layer_decomposition","svg_layering","mask_edit"]`),
`output_formats` (e.g. `["png","svg"]`), and `supports_custom_dimensions`. `null` means
unpublished: omit the size / keep your own ratio list. Never send a size or ratio that
isn't listed; image models of one provider are **not** interchangeable (e.g. Nano Banana 2
Lite is 1K only, Pro has no 1:4/4:1/1:8/8:1, Nano Banana 3 adds 8K, native transparency,
layer decomposition, upscaling and layered SVG output).

`video_gen` models list the fal endpoints by input mode, supported whole-second
durations, exact resolution tokens and explicit numeric aspect ratios. Audio mode
is `none`, `toggle` or `native` (always on). Frame and reference capabilities
can depend on the endpoint. The base rate uses TideReel's configured default
resolution and excludes temporary promotions. Pass conditions such as `no_audio`, `resolution_1080p` or
`video_edit_720p` to `price_for` to get a published alternate rate. Kling 4 edit
rates apply to output seconds plus the greater of input or output seconds. Seedance rates per second are
estimates from token-based billing, and Gemini Omni also bills input tokens.

### Rules consumers must follow

- **Ignore model kinds you don't handle.** New kinds are added additively (`realtime`
  arrived in schema 1.1, `decision` in 1.2); filter by the kinds you know instead of
  rejecting the rest. Adapter **0.4.0+** loads a kind it does not know (kept verbatim,
  with a warning). Adapters **before 0.4.0** type `kind` as a closed Literal and reject
  the whole registry when it contains `decision` — `load()` then falls back to an older
  source. Bump the adapter pin together with any snapshot that carries a new kind.
- **Call `resolve_usable(id)` / `usable(id)`, not `resolve_migration`, before calling a
  model.** The full chain skips over a deprecated model that still answers, so a release that
  deprecates a hop sends every older stored id to a successor your app may not be set up
  for. `resolve_migration` answers "what replaces this", not "what do I call".
- **`get_price(id)` migrates first** (the full chain). For a deprecated-but-still-callable id,
  that returns the *successor's* rates. A biller charging the model it calls must read
  `registry.usable(id).pricing` (or `registry.get(id).pricing` for an id it calls verbatim).
- **Ignore unknown `pricing.variants[].condition` values.** The vocabulary is open
  (`off_peak`, `batch`, `long_context_gt_200k`, …); a new condition must never break you.
  Fall back to the base rate when you don't recognise one.
- **Price long-context requests per request.** `long_context_gt_<N>k` bills the *whole
  request* at the higher card once that request's input exceeds N×1000 tokens. Use
  `price_for(id, input_tokens=…)` with each model response's own input count — never an
  agent run's total, which would overcharge.
- **Ignore unknown `reasoning` values** — the adapter already degrades them to `"none"`
  with a warning.
- `pricing: null` means *no verified price*, not free.
- The registry carries only the **current** price. Historical rates are in git history.
- Model list order is part of the contract; the active chat models are in tide_share's
  catalog order.

## Development

```bash
python3 -m venv .venv && .venv/bin/pip install -e ".[dev]"
.venv/bin/python scripts/validate.py
.venv/bin/python -m pytest
```
