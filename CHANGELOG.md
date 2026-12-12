# Changelog

Dates are the promotion date (when `stable` was moved), not the merge date.

## 2026-12-12 — Nano Banana 3 (schema_minor 5), GPT-6.3 Astra, Gemini 4 Live, GLM-5.4, Muse Ember 1.1, Qwen4-35B-A3B, FLUX 3.1 Fast, HappyWan & December lifecycle updates (v0.7.0 → v0.8.0, schema_minor 4 → 5)

138 models (84 chat, 2 decision, 6 embedding, 15 image_gen, 14 realtime, 17 video_gen), 77 migrations, 8 providers.

**Schema & adapter (additive, backward-compatible with adapter 0.4.0+)**
- Bumped `schema_minor` 4 → 5 and adapter version `0.7.0` → `0.8.0`.
- Added optional `image_gen` capability fields to `schema/registry.schema.json`, `Model`, and `scripts/validate.py` (`check_image()`): `supports_transparency`, `image_tasks`, `output_formats`, and `supports_custom_dimensions`.

**Added (9 models)**
- `google_imagen_3` (`image_gen`, `gemini-nano-banana-3`, GA 2026-12-08): 1K/2K/4K/8K + custom dimensions, all 14 aspect ratios, up to 14 reference images, native RGBA transparency (`supports_transparency: true`), raster layer decomposition, layered SVG with live text (`SVG_LAYERING`), direct upscaling (`UPSCALE`), object segmentation and mask editing; `$0.0336` (1K) / `$0.0504` (2K) / `$0.113` (4K) / `$0.3402` (8K) per image.
- `gpt-6.3-astra` (`chat`, OpenAI, 2026-12-11): 1.05M context (922K max input / 128K max output), native audio/video understanding, Persistent mode (beta, Responses API, up to 24h), Fast mode (`gpt-6.3-astra-fast`, 2×); `$8.00 / $40.00 / $0.40` cached (`long_context_gt_272k`: `$16.00 / $60.00 / $0.80`).
- `gemini-4-live` (`realtime`, Google, 2026-12-02): unified Live API successor to `gemini-3.8-live` and `gemini-3.8-live-extended-thinking`; ~0.39s TTFA, echo reduction, proactive video/screen input (`vision: true`), configurable `thinking_level` (`MINIMAL`/`LOW`/`MEDIUM`/`HIGH`), 30 standard Live voices + 2,000+ preset expressive voices; `$3.00 / $12.00` audio, `$0.75 / $4.50` text per 1M.
- `glm-5.4` (`chat`, Z.ai) & `z-ai/glm-5.4` (`chat`, OpenRouter): Loop Transformer (~750B base, API GA 2026-12-02), 1M context / 128K output, text/image/video/file in, mandatory thinking; `$1.40 / $4.40 / $0.26` cached per 1M.
- `meta/muse-ember-1.1` (`chat`, OpenRouter, 2026-12-08): 1M context with flat pricing (no 200K surcharge), vision + reasoning; `$0.07 / $0.35 / $0.002` cached per 1M (free launch promo runs through 2026-12-15).
- `qwen/qwen4-35b-a3b` (`chat`, OpenRouter, 2026-12-04): Apache 2.0 hybrid MoE (35B total / ~3B active), 1M context, native text/image/video, configurable reasoning effort; `$0.06 / $0.36 / $0.003` cached per 1M.
- `flux_3_1_fast` (`video_gen`, fal.ai, 2026-12-10): `blackforestlabs/flux-3.1/fast/*` (T2V/I2V/R2V), 5–20 s, 720p/1080p/1440p/4K, native audio, end-frame + up to 8 mixed refs; `$0.10/s` (720p), `$0.20/s` (1080p), `$0.26/s` (1440p), `$0.39/s` (4K).
- `happy_wan` (`video_gen`, fal.ai, 2026-12-07): `alibaba/happy-wan/*` (T2V/I2V/R2V/edit-video), 2–45 s, 480p/720p/1080p, native audio, dual-frame anchoring + up to 70 multimodal refs (50 images); `$0.10/s` (720p), `$0.05/s` (480p), `$0.20/s` (1080p).

**Changed (prices, deprecation, retirements)**
- `gemini-4-argon`: `2.00 / 10.00 / 0.10` → `4.00 / 20.00 / 0.20` (`effective_from: 2026-12-01`, removed `from_2026-12-01` variant); `active` → **`deprecated`** with migration `gemini-4-argon` → `gemini-4-carbon` (Google removes it from AI Studio and auto-routes API traffic to `gemini-4-carbon` effective 2026-12-15).
- `gemini-4-carbon`: `2.00 / 10.00 / 0.10` → `4.00 / 20.00 / 0.20` (`effective_from: 2026-12-01`, removed `from_2026-12-01` variant).
- `tencent/hy4-flash`: `0.035 / 0.1405 / 0.0015` → `0.07 / 0.281 / 0.003` (`effective_from: 2026-11-30`, removed `from_2026-11-30` variant).
- Retired (shutdown dates passed; all keep existing migrations): `claude-sonnet-4-5` & `claude-sonnet-4-5-thinking` (2026-11-30), `gpt-image-1-mini` (2026-12-01), `gpt-5`, `gpt-5-mini`, `gpt-5-nano`, `o3` (2026-12-11).

**Checked, unchanged**
- Anthropic: no new public API models since `claude-fable-5-2` (`claude-mythos-5-2` remains gated/non-public).
- TypeSafe (`decision`): `jev-1.14` (`jev-1.14.0`) remains the latest stable release.
- `openai_gpt_image_2` remains active on purpose until consumers carry a 2.6 mapping (before 2027-02-10).

## 2026-11-29 — Video generation models (v0.6.2 → v0.7.0, schema_minor 3 → 4)

129 models (79 chat, 2 decision, 6 embedding, 14 image_gen, 13 realtime, 15 video_gen), 76 migrations, 8 providers.

**Schema & adapter (additive, backward-compatible with adapter 0.4.0+)**
- Bumped `schema_minor` 3 → 4 and adapter version `0.6.2` → `0.7.0`.
- Added provider `fal` (`https://queue.fal.run`, `FAL_KEY`).
- Added `kind: "video_gen"` with `VideoEndpoints` (`text_to_video`, `image_to_video`, `reference_to_video`, `video_edit`), `durations`, `resolutions`, `video_tier` (`fast` / `standard` / `premium`), `audio_mode` (`none` / `toggle` / `native`), `supports_end_frame`, `flf_max_duration`, `supports_elements`, `max_elements`, `supports_reference_images`, and shared `aspect_ratios`.
- Added `video_pricing` (`per_second` USD + conditional variants) to `schema/registry.schema.json`, `Pricing`/`PricingVariant`, and `Registry.price_for()`.
- Added `check_video_gen()` invariants in `scripts/validate.py`.

**Added (`video_gen`, provider `fal`)**
- Active (14): `kling_4_0` (`$0.157/s` 720p, `$0.235/s` 1080p; edit `$0.094/$0.141/s`), `kling_4_0_flash` (`$0.094/s`; edit `$0.063/s`), `minimax_h3_max` (`$0.08/s` 768P), `minimax_h3_max_turbo` (`$0.04/s` 768P), `gemini_omni_1_2` (`$0.0819/s` 720p, FLF capped at 10 s), `flux_3_max` (`$0.17/s` 720p), `wan_3_0_prime` (`$0.14/s` 720p), `wan_3_0` (`$0.20/s` 1080p, `$0.10/s` 720p), `seedance_2_5` (`$0.473/s` 720p), `seedance_2_0` (`$0.3034/s` 720p), `happy_horse_1_1` (`$0.18/s` 1080p, `$0.14/s` 720p), `kling_o3_standard` (`$0.112/s`, `$0.084/s` mute), `kling_v3_pro` (`$0.168/s`, `$0.112/s` mute), `ltx_2_5_fast` (`$0.13/s` 1080p, `$0.09/s` 720p).
- Deprecated (1): `ltx_2_3_fast` (`$0.06/s` 1080p) with migrations `ltx_2_3_fast` and `fal-ltx2.3-fast` → `ltx_2_5_fast`.

## 2026-11-21 — Gemini 4 Neon (v0.6.1 → v0.6.2, facts only, no schema change)

114 models (79 chat, 2 decision, 6 embedding, 14 image_gen, 13 realtime), 74 migrations, 7 providers.
Read 2026-11-21 (ai.google.dev redirects to aistudio.google.com/docs): /models,
/models/gemini-4-neon, /whats-new-gemini-4-neon, /pricing, /thinking, /changelog, /deprecations.

**Added**
- `gemini-4-neon` (chat, GA 2026-11-18, paid tier only): 3.00 in / 15.00 out / 0.15 cached per 1M
  from Google's pricing page, `effective_from` 2026-11-18, no scheduled change published.
  1,048,576-token window, 65,536 default output; thinking_level low/medium/high/xhigh (default
  high, `minimal` rejected); in-range temperature/top_p/top_k ignored, out-of-range a 400, so
  `allows_temperature` false. `reasoning` is `google_budget` like the rest of the family: the
  vocabulary has no value for thinking levels yet, so each consumer still picks the config shape.

**Checked, unchanged**
- No Google status change since v0.5.3: the deprecations page lists no shutdown date for any
  active Google id in the registry.
- Voice (realtime) models, read the same day: `gemini-3.8-live` and
  `gemini-3.8-live-extended-thinking` are current (audio 3.00 in / 12.00 out, no shutdown date);
  nothing newer is in Google's Live list. OpenAI's `gpt-realtime-2.1`, `gpt-realtime-2.1-mini`
  and `gpt-audio-1.5` are current with no shutdown date.
- OpenAI and Anthropic deprecations pages: no new entry for an active id. `openai_gpt_image_2`
  stays active on purpose (v0.5.4), although OpenAI lists a 2027-02-10 shutdown.

**Coming up (not applied, the dates have not arrived)**
- 2026-12-01: `gemini-4-argon` and `gemini-4-carbon` go to 4.00 / 20.00 / 0.20. The rate is
  already in each model's `from_2026-12-01` variant; on that day move it to the base rate.
- 2027-01-01: `gemini-3.8-flash` and `gemini-3.6-flash` go to 1.50 / 7.50 / 0.15.

**Not added**
- `gemini-decision-1` (Decisions API, 2026-11-11): fits `kind: "decision"`, but its price was read
  only from a summary of the pricing page (0.10 in per 1M) and the rubric question type string is
  not documented. TODO: read the price page and the Decisions API reference, then add it.
- Google's new TTS, transcription, video (`gemini-omni-1.2-flash`) and world (`genie-4`) models
  have no kind in the schema.
- Voice models that do not fit the realtime shape yet: `gemini-3.5-live-translate-preview`
  (speech-to-speech translation, no text rates published) and OpenAI's `gpt-live-1.1`,
  `gpt-realtime-translate`, `gpt-live-transcribe` (billed per minute, not per token). TODO: decide
  whether the realtime pricing shape should take per-minute rates.
- `gemini-live-2.5-flash-native-audio` (active here) is on none of the Gemini Developer API pages
  read today. TODO: confirm where the id is served before changing its status.

## 2026-11-18 — Qwen4 Max priced from OpenRouter's Alibaba endpoint (v0.6.0 → v0.6.1, facts only, no schema change)

113 models (78 chat, 2 decision, 6 embedding, 14 image_gen, 13 realtime), 74 migrations, 7 providers.
Read 2026-11-18: openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints (the Alibaba endpoint,
`qwen/qwen4-max-20261115`, lists prompt 0.000001425, completion 0.000004275, input_cache_read
0.00000007125, `discount` 0.05, no end date) and Alibaba Model Studio's model-pricing page
(qwen4-max: International/Singapore 1.5 / 4.5 / 0.075; China, Hong Kong, Frankfurt, Virginia,
Tokyo 1.413 / 4.24 / 0.071; a single 0-1M tier, no end date for any discount).
An `openrouter` entry records OpenRouter's first-party endpoint rate, so this one follows the
same convention. No dated variant: OpenRouter publishes no end date for the discount.

**Changed**
- `qwen/qwen4-max` pricing `null` → 1.425 in / 4.275 out / 0.07125 cached per 1M (OpenRouter's
  Alibaba endpoint, 5% below Alibaba's International list of 1.50 / 4.50 / 0.075). The
  description states both. This closes the v0.5.3 TODO for `qwen/qwen4-max`.

## 2026-11-18 — resolve_usable, AI_MODEL_REGISTRY_FILE, migration impact report and consumer contract gate (v0.5.4 → v0.6.0, adapter + tooling, registry data unchanged)

113 models (78 chat, 2 decision, 6 embedding, 14 image_gen, 13 realtime), 74 migrations, 7 providers.
`registry.json` is byte-identical to v0.5.4. This release is the fix for how v0.5.3 broke
consumers: deprecating `openai_gpt_image_2` made it a hop instead of a chain end, every retired
image id resolved past it to 2.6 Sunburst, and three apps that read `stable` at runtime broke
without a pin bump. The release script only checked that their adapters could parse the file.

**Added (adapter)**
- `Registry.resolve_usable(id)` and `Registry.usable(id)`: the id / model to call now. An
  active or deprecated id comes back as given (alias included); a retired or unknown id steps
  along `migrations` and stops at the first model that is not retired. Retired A → deprecated
  B → active C gives B, where `resolve_migration` gives C. A retired model reached through an
  alias with no migration of its own follows its canonical id's migration. This is the rule
  each consumer had hand-written as `resolve_usable`; they can now call the adapter's.
  `get`, `resolve`, `resolve_migration`, `get_price` and `price_for` are unchanged:
  `get_price` still follows the full chain.
- `AI_MODEL_REGISTRY_FILE` (exported as `ai_model_registry.OVERRIDE_ENV`): when set to a
  non-empty path, `load()` reads exactly that file whatever its arguments say, writes no
  cache and raises on a missing or invalid file instead of falling back.

**Added (tooling)**
- `scripts/impact.py` and a **migration impact** step in `release.py` (dry run included):
  against `stable`, the models whose status changed, the stored ids an app would now call as
  another model (`resolve_usable`), and the ids whose full chain moved (`resolve_migration`,
  so `get_price`). Read through this repo's own `Registry`. Informational, never blocking.
  Run on v0.5.4 → v0.5.3 it lists `gpt-image-1.5`, `openai/gpt-image-1.5`, `gpt-image-1`,
  `dall-e-2` and `dall-e-3` moving to `openai_gpt_image_2_6_sunburst` on the full chain, while
  their `resolve_usable` stays `openai_gpt_image_2`.
- **Consumer contract gate** in `release.py`: each consumer with a `contract_test` in
  `consumers.json` runs it from its working tree and venv with `AI_MODEL_REGISTRY_FILE` set to
  the candidate `registry.json`. Any failure stops the release, dry run included, unless
  `--skip-contract-tests`. Consumers with no contract test, or whose adapter predates the
  override, are listed as not gated.
- `consumers.json` fields `contract_test` and `registry_test` (both optional, shape in
  `consumers.example.json`). `update_consumers.py --verify` now runs `registry_test` when a
  repo has one and its full `test` otherwise; `--full` forces the full suite. `consumers.py
  status` shows both per repo.

**Docs**
- MAINTAINING.md: the two resolution rules, why a status change that makes an id a hop needs
  the impact report read first, the contract gate, and how to write a consumer contract test
  (invariants only: no counts, no catalog order).

TODO (carried from v0.5.4): deprecate `openai_gpt_image_2` (migration →
`openai_gpt_image_2_6_sunburst`) before 2027-02-10, once every consumer with image setup
(tide_backend, ndr_backend, ndr_backend_ai_assistant) has a 2.6 Sunburst mapping, a
`contract_test` in `consumers.json`, an adapter ≥ 0.6.0, and passes the contract gate in
`release.py --dry-run` with the deprecation applied.

## 2026-11-18 — gpt-image-2 back to active, gpt-4o-mini-realtime-preview migrates to the mini tier (v0.5.3 → v0.5.4, facts only, no schema change)

113 models (78 chat, 2 decision, 6 embedding, 14 image_gen, 13 realtime), 74 migrations, 7 providers.
Same-day patch for two migration effects of v0.5.3 found while bumping the consumers. No provider
fact changed; the pages are the ones read for v0.5.3.

**Changed**
- `openai_gpt_image_2` deprecated → **active** again, and its two migrations
  (`openai_gpt_image_2`, `openai/gpt-image-2` → `openai_gpt_image_2_6_sunburst`) are removed.
  OpenAI's notice stands (2026-11-10, shutdown 2027-02-10, replacement `gpt-image-2.6-sunburst`
  or `gpt-image-2.6-flare`) and stays in the description. Reason: `resolve_migration` follows a
  chain to its end, so deprecating `gpt-image-2` sent every retired image id (`gpt-image-1.5`,
  `openai/gpt-image-1.5`, `gpt-image-1`, `dall-e-2`, `dall-e-3`) on to 2.6 Sunburst. Consumers
  that fetch `stable` at runtime and have no 2.6 mapping broke without a pin bump: ndr_backend
  answered HTTP 400 for a stored `openai/gpt-image-1.5`, and tide_backend's image picker (active
  models only) lost its only OpenAI entry. The chains end at `openai_gpt_image_2` again.
- `gpt-4o-mini-realtime-preview` migration `gpt-realtime-2.1` → **`gpt-realtime-2.1-mini`**. The
  migration only took effect when the model became `retired` in v0.5.3; the mini tier (audio
  10 / 20 per 1M) is the like-for-like successor, not the flagship (32 / 64). OpenAI's named
  replacement is `gpt-realtime-mini`, which is not a registry id.
- `generated_at` → 2026-11-18T20:30:00Z.

TODO: deprecate `openai_gpt_image_2` (migration → `openai_gpt_image_2_6_sunburst`) once
tide_backend, ndr_backend and ndr_backend_ai_assistant carry a 2.6 Sunburst mapping, and before
2027-02-10. A status change that lengthens a migration chain needs every consumer of the old
ids checked first.

## 2026-11-18 — Claude Fable 5.2, GPT-6.2 Sol + Astra, Gemini 4 Carbon + Hydrogen, Hy4 + Hy4 flash, Qwen4 Max, Muse Ember, GLM-5.3 FlashX, gpt-image-2 deprecated (v0.5.2 → v0.5.3, facts only, no schema change)

113 models (78 chat, 2 decision, 6 embedding, 14 image_gen, 13 realtime), 76 migrations, 7 providers.
Facts read from the providers' own pages on 2026-11-18 (OpenAI, Anthropic, Google, OpenRouter,
Z.AI, TypeSafe, plus Tencent, Alibaba and Meta pricing pages for the new OpenRouter slugs).

Deprecation review (2026-11-18):
- OpenAI: besides the two changes below, no active id is on the deprecations page. Dates
  unchanged: `gpt-5`, `gpt-5-mini`, `gpt-5-nano`, `o3` 2026-12-11; `gpt-image-1-mini` 2026-12-01;
  `gpt-5.1`, `gpt-5.4-nano` 2027-04-01; the dated `gpt-4o` / `gpt-4o-mini` / `gpt-4.1` /
  `gpt-4.1-mini` snapshots 2027-01-14. The page shows `gpt-image-1.5` shutting down 2026-12-01
  while the registry already has it `retired`; left as is.
- Anthropic: nothing deprecated since 2026-10-26. `claude-sonnet-4-5` retires 2026-11-30
  (unchanged). Anthropic still lists `claude-opus-4-8`, `-4-7`, `-4-6`, `-4-5` and
  `claude-sonnet-4-6` as Active; the registry keeps them `deprecated` (existing convention).
  `claude-haiku-4-5` and `claude-opus-4-5` are past or near their "not sooner than" dates with
  no notice.
- Google: no active id deprecated. `gemini-3.1-flash-lite` 2027-05-07 unchanged.
  `gemini-3.1-pro-preview` has no shutdown date and no stable successor.
  `gemini-live-2.5-flash-native-audio` and `gemini-2.5-flash-native-audio-preview-09-2025`
  appear on no Gemini API page; left as they are.
- OpenRouter: all six existing slugs return 200; first-party endpoint prices unchanged
  (`moonshotai/kimi-k3`, `moonshotai/kimi-k3.1-pro`, `z-ai/glm-5.3-flash`,
  `deepseek/deepseek-v4-pro-0813`, `deepseek/deepseek-v4.1-flash-1017`).
  `deepseek/deepseek-v4-pro` (deprecated) is served by third-party hosts only. No successor to
  any carried slug (no DeepSeek snapshot after 1017, no Kimi K3.2/K4, no GLM 5.4/6).
- Z.AI direct: `glm-5.3-flash` still current at 0.15 / 0.03 / 0.50.
- TypeSafe: see **Changed**.

**Added**

| id | kind | api_model_id | price (USD per 1M unless noted) | source |
|---|---|---|---|---|
| `claude-fable-5-2` | chat | `claude-fable-5-2` | in 8.00 · cached 0.20 · out 40.00 | platform.claude.com/docs/en/about-claude/pricing + /models/overview + /models/fable-5-2/overview + /model-deprecations (released 2026-11-09) |
| `gemini-4-carbon` | chat | `gemini-4-carbon` | 2.00 / 0.10 / 10.00 (intro through 2026-11-30); variant `from_2026-12-01` 4.00 / 0.20 / 20.00 | ai.google.dev/gemini-api/docs/pricing + /models/gemini-4-carbon + /changelog (GA 2026-11-10) |
| `gemini-4-hydrogen` | chat | `gemini-4-hydrogen` | 1.50 / 0.075 / 7.50 | same pricing page + /models/gemini-4-hydrogen (GA 2026-11-12) |
| `gpt-6.2-sol` | chat | `gpt-6.2-sol` | 2.00 / 0.10 / 10.00; `long_context_gt_272k` 4.00 / 0.20 / 15.00 | developers.openai.com/api/docs/pricing + /models/gpt-6.2-sol + /changelog (released 2026-11-17) |
| `gpt-6.2-astra` | chat | `gpt-6.2-astra` | 8.00 / 0.40 / 40.00; `long_context_gt_272k` 16.00 / 0.80 / 60.00 | same + /models/gpt-6.2-astra (released 2026-11-17) |
| `tencent/hy4` | chat | `tencent/hy4` | 0.417 / 0.021 / 1.2505 (Tencent launch rate, 50% of list); variant `from_2027-01-01` 0.834 / 0.042 / 2.501 | openrouter.ai/api/v1/models/tencent/hy4/endpoints (Tencent endpoint) + www.tencentcloud.com/document/product/1300/78937 (on OpenRouter 2026-11-04) |
| `tencent/hy4-flash` | chat | `tencent/hy4-flash` | 0.035 / 0.0015 / 0.1405 (launch rate); variant `from_2026-11-30` 0.07 / 0.003 / 0.281 | same two pages (on OpenRouter 2026-11-16) |
| `qwen/qwen4-max` | chat | `qwen/qwen4-max` | `null`, see TODO | openrouter.ai/api/v1/models/qwen/qwen4-max/endpoints + www.alibabacloud.com/help/en/model-studio/model-pricing (on OpenRouter 2026-11-16) |
| `meta/muse-ember` | chat | `meta/muse-ember` | 0.10 / 0.004 / 0.50 | openrouter.ai/api/v1/models/meta/muse-ember/endpoints (Meta endpoint) + dev.meta.ai/docs/pricing-rate-limits (on OpenRouter 2026-11-09) |
| `glm-5.3-flashx` | chat | `glm-5.3-flashx` | 0.37 / 0.075 / 1.25 | docs.z.ai/guides/overview/pricing + /guides/vlm/glm-5.3-flash.md |
| `z-ai/glm-5.3-flashx` | chat | `z-ai/glm-5.3-flashx` | 0.37 / 0.075 / 1.25 (Z.AI endpoint) | openrouter.ai/api/v1/models/z-ai/glm-5.3-flashx/endpoints |

The 11 chat models are appended after `deepseek/deepseek-v4.1-flash-1017` in the order above.

`claude-fable-5-2` is cheaper than `claude-fable-5-1` (10 / 50). Adaptive thinking is always on
(effort low..max, default high), temperature is not accepted, forced `tool_choice` is rejected,
30-day data retention is required and retirement is not sooner than 2027-11-09. Flags are the same as
`claude-fable-5-1`.

`gemini-4-carbon` is not on the free tier; `gemini-4-hydrogen` is. Both accept implicit caching
only, and both have `allows_temperature: false` because Google's 2026-07-21 changelog entry
deprecates temperature/top_p/top_k and its "what's new in Gemini 3.6" page says they are ignored
on 3.6 Flash and 3.5 Flash-Lite and return an HTTP 400 in later generations (neither Gemini 4
model page documents temperature). `server_web_tools: false`
matches the other Gemini entries although both pages list Grounding with Google Search.

For GPT-6.2, reasoning effort `none` is rejected; OpenAI's pages do not list the full effort set
for 6.2, so the descriptions do not claim one. Tool calling requires the Responses API.
`needs_pdf_rasterization` is `false` (OpenAI's PDF guide: vision-capable models ingest PDFs
natively). No dated snapshot ids are listed.

Tencent: OpenRouter's Tencent endpoint equals Tencent's own 50% launch rate. The base price is the
launch rate with `effective_from`; Tencent's list price is the dated variant. The `tencent/hy4`
discount ends 2026-12-31 23:59:59 Beijing time; the `tencent/hy4-flash` discount ends 2026-11-30
12:00 Beijing time. `tencent/hy4-flash` weights are on Hugging Face (`tencent/Hy4-flash`, Tencent
Hy License); the weights of `tencent/hy4` could not be confirmed.

`qwen/qwen4-max` has `pricing: null` because the two sources disagree in USD. OpenRouter's
Alibaba endpoint lists 1.425 / 0.07125 / 4.275 (a 5% OpenRouter discount); Alibaba Model Studio
lists 1.50 / 0.075 / 4.50 (International, Singapore) and 1.413 / 0.071 / 4.24 (other regions).
Both are recorded in the description. Alibaba does not say the weights are open.

`meta/muse-ember`: Meta's own API has an over-200K-input tier (0.30 / 0.012 / 1.50) that
OpenRouter's endpoint does not list; it is in the description only, with no variant. The Meta
direct id is `muse-ember-1.0`. Meta makes no open-weights claim for it.

`glm-5.3-flashx`: thinking cannot be disabled (`thinking.type` only accepts `enabled`); 1M
context, 128K max output. Z.AI's release notes give no release date.

TODO: `qwen/qwen4-max` has `pricing: null`; fill it once the OpenRouter and Alibaba USD rates
agree or one source is chosen.

**Changed**
- `openai_gpt_image_2` active → **deprecated**. developers.openai.com/api/docs/deprecations:
  notice 2026-11-10, shutdown 2027-02-10, covers `gpt-image-2` and `gpt-image-2-2026-04-21`,
  replacement `gpt-image-2.6-sunburst` or `gpt-image-2.6-flare`. New migrations
  `openai_gpt_image_2` → `openai_gpt_image_2_6_sunburst` and `openai/gpt-image-2` →
  `openai_gpt_image_2_6_sunburst` (alias key, same precedent as `openai/gpt-image-1.5`;
  `resolve_migration` does not look up aliases). Consequence: the chains from `gpt-image-1.5`,
  `openai/gpt-image-1.5`, `gpt-image-1`, `dall-e-2` and `dall-e-3` now end at
  `openai_gpt_image_2_6_sunburst` instead of `openai_gpt_image_2`. `gpt-image-1-mini` still →
  `openai_gpt_image_2_6_flare`. Consumers that map image ids to their own endpoint ids (fal) need
  a 2.6 Sunburst mapping before they bump.
- `gpt-4o-mini-realtime-preview` deprecated → **retired**. Same deprecations page: shut down
  2026-05-07 (notice 2025-09-15, OpenAI's named replacement `gpt-realtime-mini`); the existing
  migration → `gpt-realtime-2.1` is unchanged. (`gpt-4o-mini-realtime`, without `-preview`, is a
  different id that shuts down 2027-01-20; it is not in the registry.)
- `gpt-5.6-sol` description: the promotional price is "available until November 30, 2026" on the
  pricing page (was "at least through 2026-11-21").
- `jev-1.13`, `jev-1.14`: `vision` false → **true**. docs.typesafe.ai/models.md + /changelog.md
  (2026-10-14) + /images.md: both accept text and PNG/JPEG images; images need the
  `TypeSafe-Danger-Zone-Images: true` header and TypeSafe labels image support "Dreamer-ready",
  not production-ready. The header `TypeSafe-Danger-Zone-Long-Context: true` raises the
  per-request and per-question limits to 262k at the same price. The Box question type (bounding
  box on an image) exists on 1.14 only, with the same not-production label, so `question_types`
  is unchanged. There is no `jev-1.15`; `jev-latest` still → `jev-1.14.0`; price and limits are
  unchanged. Checked: no consumer reads `vision` for decision models.
- `generated_at` → 2026-11-18.

**Fixed**
- `gemini-3.1-flash-live-preview` and `gemini-2.5-flash-native-audio-preview-12-2025`: the
  2026-11-17 shutdown recorded on 2026-10-26 did not happen. The Gemini deprecations page on
  2026-11-18 shows no shutdown date announced for the first and 2027-03-31 for the second;
  replacement `gemini-3.8-live` for both. Descriptions corrected; both stay **deprecated**.
  Google's changelog has no entry for the date change.
- `gemini-3.5-flash-lite` `allows_temperature` true → **false**; the description no longer says
  temperature is supported. aistudio.google.com/docs/whats-new-gemini-3.6 (linked from the model
  page): "Starting with Gemini 3.6 Flash and Gemini 3.5 Flash-Lite" the parameters
  `temperature`, `top_p` and `top_k` "are deprecated and ignored"; "Remove these parameters from
  all requests." The model now matches `gemini-3.6-flash` and `gemini-3.8-flash`. Price unchanged.

Re-checked, unchanged: every active OpenAI chat price (`gpt-5.6-sol`, `gpt-5.6-terra`,
`gpt-5.6-luna`, `gpt-6-astra`, `gpt-6-sol`, `gpt-6-luna`, `gpt-6.1-sol`, `gpt-6.1-terra`),
realtime `gpt-realtime-2.1`, `gpt-realtime-2.1-mini` and `gpt-audio-1.5`, every active
Anthropic price, `gemini-4-argon`, `gemini-3.8-flash`, `gemini-3.6-flash`,
`gemini-3.5-flash-lite` (price), `gemini-3.1-pro-preview`, the Google image and Live models,
`gemini-embedding-2`, and the OpenAI embeddings.

Not added:
- `gemini-decision-1` (Google Decisions API, released 2026-11-11, 0.10 per 1M input): the
  maintainer's call for now; limits are not published.
- `claude-mythos-5-2` (released 2026-11-09, same price as `claude-fable-5-2`) and `gpt-6-cyber`:
  verified-access only.
- `z-ai/glm-5.3-flashx-legal` and `glm-5.3-flashx-legal`: specialised variant, same price as
  FlashX.
- `kimi-k3.1-pro-highspeed` (4.00 / 0.20 / 20.00): an OpenRouter endpoint of the existing
  `moonshotai/kimi-k3.1-pro` slug, not a slug. Moonshot now prices cache writes separately (K3.1
  Pro 2.00 for 5m / 4.00 for 1h); the schema has no cache-write field.
- `thinkingmachines/inkling-2-small`: no first-party endpoint on OpenRouter.
- No matching kind in the schema: OpenAI `gpt-live-1`, `gpt-realtime-translate`,
  `gpt-transcribe`, `gpt-live-transcribe`, `gpt-realtime-whisper`; Google
  `gemini-omni-1.2-flash` (video), plus the TTS / transcribe models already listed on 2026-10-26.

## 2026-11-08 — GPT Image 2.6 Sunburst + Flare (v0.5.1 → v0.5.2, facts only, no schema change)

102 models (67 chat, 2 decision, 6 embedding, 14 image_gen, 13 realtime), 74 migrations, 7 providers.
Facts read from OpenAI's model, pricing and deprecations pages and fal's model pages on 2026-11-08.

**Added**

| id | kind | api_model_id | price | source |
|---|---|---|---|---|
| `openai_gpt_image_2_6_sunburst` | image_gen | `gpt-image-2.6-sunburst` | `null` — token-priced, see below | developers.openai.com/api/docs/models/gpt-image-2.6-sunburst + /pricing (released 2026-11-04) |
| `openai_gpt_image_2_6_flare` | image_gen | `gpt-image-2.6-flare` | `null` — token-priced, see below | developers.openai.com/api/docs/models/gpt-image-2.6-flare + /pricing (released 2026-11-04) |

Both are appended after the GPT Image 2.5 pair, with `openai/gpt-image-2.6-*` aliases (fal serves
them at `openai/gpt-image-2.6/{sunburst,flare}/{text-to-image,edit}`; fal endpoint ids stay
consumer-local). OpenAI lists no dated snapshot aliases. Token rates are identical to 2.5 —
text in $5 (cached $1.25), image in $8 (cached $2), image out $30 per 1M — and recorded in each
`description`; the Batch endpoint is **not supported** for either (unlike 2.5, where Batch is half).
New in 2.6: a reasoning-effort ("complexity") setting, markup-guided edits (markup image), SVG
output and animated GIF output. Sunburst is the most detailed ("4K detail"), Flare the faster,
smaller one. `max_reference_images`, `image_sizes` and `aspect_ratios` are not published per model,
so they stay `null` / absent like the 2.5 entries. Same shape gap as 2.5: no per-image price, so
`pricing: null` until an `image_token_pricing` shape exists.

Deprecation review (2026-11-08, OpenAI only — no image or chat entry changed elsewhere):
- developers.openai.com/api/docs/deprecations (entry dated 2026-06-02): `gpt-image-1-mini`,
  `gpt-image-1.5` and `chatgpt-image-latest` shut down 2026-12-01, replacement
  `gpt-image-2.6-sunburst` or `gpt-image-2.6-flare`. `gpt-image-1-mini` stays **deprecated**
  (still callable); its description now names the 2.6 pair and its migration moves
  `openai_gpt_image_2` → **`openai_gpt_image_2_6_flare`** (the cheap tier's closest successor;
  consumers honour a deprecated id verbatim, so this only applies once it retires).
  `gpt-image-1.5` is already `retired` → `openai_gpt_image_2` (a real, active model; left as is).
  `chatgpt-image-latest` was never in the registry.
- `gpt-image-1` shut down 2026-10-23 — already `retired`. `gpt-image-2` and `gpt-image-2.5-*`
  are not on the page and stay `active`.

## 2026-10-26 — Gemini 4 Argon + 3.6 Flash, Kimi K3.1 Pro, GPT-6.1 Terra, DeepSeek first-party slugs, Jev 1.14, Google/OpenAI/Anthropic deprecations, price fills (v0.5.0 → v0.5.1, facts only, no schema change)

100 models (67 chat, 2 decision, 6 embedding, 12 image_gen, 13 realtime), 74 migrations, 7 providers.
Every figure was read from the provider's own page on 2026-10-26 (four Opus 5.5 research
passes, every number re-checked against the page before landing).

Deprecation review (2026-10-26):
- Google (ai.google.dev/gemini-api/docs/deprecations, updated 2026-10-22): `gemini-3.5-flash`
  deprecated 2026-10-08, removed from the pricing page and auto-routed to `gemini-3.6-flash`
  → **deprecated**, migration → `gemini-3.6-flash` (added). `gemini-3.1-flash-image`
  (`google_imagen_flash`) deprecated 2026-10-06, replacement `gemini-nano-banana-2.1`, no
  shutdown date → **deprecated**, migration → `google_imagen_flash_2_1`; its alias
  `gemini-2.5-flash-image` stays (tide_backend). Shutdown dates recorded in descriptions:
  `gemini-3.1-flash-live-preview` and `gemini-2.5-flash-native-audio-preview-12-2025`
  → 2026-11-17; `gemini-3.1-flash-lite` → 2027-05-07. `gemini-live-2.5-flash-native-audio`
  appears on no Gemini API page (models, pricing, deprecations); left `active`, noted in its
  description. Gemini 3.7 Flash (never in the registry) was deprecated the same day.
- OpenAI (developers.openai.com/api/docs/deprecations): `o4-mini` shut down 2026-10-23 and
  `gpt-4o-realtime-preview` shut down 2026-05-07 → **retired**. Dates recorded: `gpt-5`,
  `gpt-5-mini`, `gpt-5-nano`, `o3` → 2026-12-11; `gpt-image-1-mini` → 2026-12-01; `gpt-5.1`,
  `gpt-5.4-nano` → 2027-04-01; the dated `gpt-4o` / `gpt-4o-mini` / `gpt-4.1` /
  `gpt-4.1-mini` snapshots → 2027-01-14 (replacement `gpt-6-luna`). No active OpenAI id is
  listed. `gpt-6-sol` is not deprecated, but its page now points to `gpt-6.1-sol`.
- Anthropic (platform.claude.com/docs/en/about-claude/model-deprecations): `claude-opus-4-1`,
  `claude-opus-4`, `claude-sonnet-4`, `claude-sonnet-3-7`, `claude-haiku-3-5` are past their
  retirement dates → **retired**. `claude-sonnet-4-5` retires 2026-11-30 (replacement
  `claude-sonnet-5-5`), recorded. **Not changed:** Anthropic lists `claude-opus-4-8` (not
  before 2027-05-28), `-4-7` (2027-04-16), `-4-6` (2027-02-05), `-4-5` (2026-11-24) and
  `claude-sonnet-4-6` (2027-02-17) as Active "legacy" models; the registry keeps them
  `deprecated` so consumers keep hiding superseded tiers. `claude-haiku-4-5` stays active
  (its "not sooner than 2026-10-15" date passed without a notice).
- OpenRouter: every active slug returns 200 on `/api/v1/models/<slug>/endpoints`.
  `deepseek/deepseek-v4-pro` still resolves but DeepSeek's own endpoint moved to
  `deepseek/deepseek-v4-pro-0813`; the old slug is third-party hosts only → **deprecated**,
  migration → `deepseek/deepseek-v4-pro-0813` (added). `zai/glm-5.3-flash` → 404, retirement
  confirmed. Moonshot names `kimi-k3.1-pro` the successor of K3 but gives K3 no retirement
  date, so `moonshotai/kimi-k3` stays active.
- TypeSafe (docs.typesafe.ai/models.md): `jev-1.14.0` is `jev-latest` since 2026-10-14;
  `jev-1.13.0` is still listed as current, no deprecation.

**Added**

| id | kind | api_model_id | price (USD per 1M unless noted) | source |
|---|---|---|---|---|
| `gemini-4-argon` | chat | `gemini-4-argon` | in 2.00 · cached 0.10 · out 10.00 (intro through 2026-11-30); variant `from_2026-12-01` 4.00 / 0.20 / 20.00 | ai.google.dev/gemini-api/docs/pricing + /models/gemini-4-argon + /latest-model, read 2026-10-26 (GA 2026-10-13) |
| `gemini-3.6-flash` | chat | `gemini-3.6-flash` | 0.75 / 0.075 / 3.75 (intro through 2026-12-31); variant `from_2027-01-01` 1.50 / 0.15 / 7.50 | same pricing page + /models/gemini-3.6-flash, read 2026-10-26 (GA 2026-07-21) |
| `moonshotai/kimi-k3.1-pro` | chat | `moonshotai/kimi-k3.1-pro` | 2.00 / 0.20 / 10.00 (Moonshot endpoint) | openrouter.ai/api/v1/models/moonshotai/kimi-k3.1-pro/endpoints + platform.kimi.ai/docs/pricing/chat, read 2026-10-26 (released 2026-10-23) |
| `gpt-6.1-terra` | chat | `gpt-6.1-terra` | 1.00 / 0.05 / 5.00; `long_context_gt_272k` 2.00 / 0.10 / 7.50 | developers.openai.com/api/docs/pricing + /models/gpt-6.1-terra, read 2026-10-26 (released 2026-10-26) |
| `deepseek/deepseek-v4-pro-0813` | chat | `deepseek/deepseek-v4-pro-0813` | peak 1.32 / 0.044 / 3.96; `off_peak` 0.66 / 0.022 / 1.98 | openrouter.ai …/deepseek/deepseek-v4-pro-0813/endpoints (DeepSeek endpoint) + api-docs.deepseek.com/quick_start/pricing/, read 2026-10-26 |
| `deepseek/deepseek-v4.1-flash-1017` | chat | `deepseek/deepseek-v4.1-flash-1017` | peak 0.30 / 0.006 / 1.20; `off_peak` 0.15 / 0.003 / 0.60 | same two pages, read 2026-10-26 (released 2026-10-17) |
| `jev-1.14` | decision | `jev-1.14.0` | 0.042 in, output free | docs.typesafe.ai/models.md, read 2026-10-26 (available 2026-10-14) |

The six chat models are appended after `claude-haiku-5-5` in that order; `jev-1.14` follows
`jev-1.13` and takes over the `jev-latest` alias. DeepSeek's base price is the **peak** rate
(01:00–04:00 and 06:00–10:00 UTC, Mon–Fri, excluding Chinese public holidays); every other
hour is the `off_peak` variant at half price. OpenRouter's top-level `/models` price is the
cheapest host (often a quantized third-party copy, e.g. Kimi K3 at 0.20/20); the registry
records the **first-party endpoint** rate and says so in each description. OpenRouter may
still route to a cheaper host, so the billed rate can be lower than recorded.

`gemini-4-argon` ignores `temperature`/`top_p`/`top_k`, accepts only implicit caching, and
is not on the free tier. `gemini-3.6-flash`'s card does not mention temperature; Google
deprecated the parameter on 2026-07-21 (the model's GA date), so `allows_temperature` is
`false`. Kimi K3.1 Pro's reasoning cannot be disabled (`reasoning_effort` low/high/max,
default max); its highspeed variant (4.00 / 20.00) is an OpenRouter *endpoint* of the same
slug, not a slug. Moonshot direct (`kimi-k3.1-pro` at api.moonshot.ai/v1) is not a registry
provider; add one if an app needs it.

**Fixed**
- `gpt-audio-1.5` text rates were wrong: `text_input_per_1m` 4.00 → **2.50**,
  `text_output_per_1m` 16.00 → **10.00**, `cached_input_per_1m` 0.40 → **null** (OpenAI
  publishes no cached rate for it). Audio 32 / 64 unchanged. Source:
  developers.openai.com/api/docs/pricing + /models/gpt-audio-1.5, read 2026-10-26.
- `moonshotai/kimi-k3` `vision` false → **true** (image + video input on both OpenRouter
  and Moonshot).
- `pricing: null` filled from provider pages (all read 2026-10-26):
  - `gemini-3.1-pro-preview`: 2.00 / 0.20 / 12.00; `long_context_gt_200k` 4.00 / 0.40 / 18.00.
  - `gemini-3.1-flash-lite` (deprecated): 0.25 / 0.025 / 1.50.
  - `text-embedding-3-small` 0.02, `text-embedding-3-large` 0.13, `text-embedding-ada-002`
    0.10 (output 0). OpenAI has no newer embedding model; Anthropic publishes none.
  - `moonshotai/kimi-k3`: 3.00 / 0.30 / 15.00 (Moonshot endpoint).
  - `z-ai/glm-5.3-flash`: 0.15 / 0.03 / 0.50 (Z.AI endpoint; matches the direct price).
- `gpt-5.6-sol`, `gpt-5.6-terra`, `gpt-5.6-luna` gain the `long_context_gt_272k` card they
  were missing: 8 / 0.80 / 30, 4 / 0.40 / 18, 0.40 / 0.04 / 1.80. `gpt-5.6-sol`'s base
  price is promotional, published as available at least through 2026-11-21.
- `generated_at` is now 2026-10-26.

Re-checked, unchanged: every other active Google, OpenAI and Anthropic price, including
`gpt-6.1-sol` (2 / 0.10 / 10; long-context 4 / 0.20 / 15), `gpt-6-astra`,
`claude-fable-5-1` (cached 0.25), `claude-opus-5-5`, `claude-haiku-5-5`, the four Google
image models and both Live models. Live API voices are still the same 30.

Still `pricing: null`: `openai_gpt_image_2`, `openai_gpt_image_2_5_sunburst`,
`openai_gpt_image_2_5_flare` — OpenAI publishes token rates only (image in 8.00, cached
2.00, out 30.00; text in 5.00, cached 1.25; batch half; cached rates only through the
Responses image tool), now recorded in the descriptions. The per-image estimates in
OpenAI's image guide exist only for `gpt-image-2` and are labelled estimates, so they are
not copied. `gemini-3.5-flash` keeps null (deprecated; `get_price` migrates to 3.6 Flash).

Not added (no matching kind in the schema): Google's `gemini-3.8-flash-tts`,
`gemini-3.8-flash-lite-tts`, `gemini-3.5-transcribe`, `gemini-omni-1.1-flash`, OpenAI's
`gpt-live-1`, `gpt-transcribe`, ElevenLabs v4, Voxtral TTS. A `tts` / `transcribe` kind
would be an additive schema_minor bump. Not added (restricted access): `claude-mythos-5`,
`claude-mythos-5-1`, `gpt-rosalind-*`, `gpt-5.6-cyber`. Candidates reviewed and left out
for now: `x-ai/grok-4.7`, `minimax/minimax-m3.1-flash`, `mistralai/mistral-large-4-0`
(preview), `meta/muse-wonder`, Z.ai `glm-5.3` / `glm-5.3-flashx`, Perplexity's
`pplx-decider-v1.2` decision model (needs a new provider).

**Tooling.** `.github/workflows/ci.yml` now runs on `workflow_dispatch` only (push and
pull_request triggers removed; `concurrency` with cancel-in-progress added). Validation
runs locally before a release and again inside the promote run; `scripts/release.py`
is unchanged.

**Compatibility.** No schema change. The `stable` adapter (v0.5.0) loads this registry
unchanged. Adapters before 0.4.0 still reject the `decision` kind (two consumers).

## 2026-10-08 — image capability fields + `price_for()` (v0.4.2 → v0.5.0, schema_minor 2 → 3, additive)

93 models (61 chat, 1 decision, 6 embedding, 12 image_gen, 13 realtime), 71 migrations, 7 providers.

**Schema (additive, schema_minor 3).** `image_gen` models may carry three new optional
fields. Validation fails if they appear on any other kind, and `default_image_size` must be
one of `image_sizes`.
- `image_sizes`: size tokens spelled as the API wants them.
- `default_image_size`.
- `aspect_ratios`.

They are filled for the four Google models from ai.google.dev/gemini-api/docs/image-generation
and the /models/<id> cards, read 2026-10-08:

| id | image_sizes | default | aspect_ratios |
|---|---|---|---|
| `google_imagen_flash` | 512, 1K, 2K, 4K | 1K | all 14 (incl. 1:4, 4:1, 1:8, 8:1) |
| `google_imagen_flash_2_1` | 1K, 2K, 4K | 1K | all 14 |
| `google_imagen_pro` | 1K, 2K, 4K | 1K | 10 (no 1:4, 4:1, 1:8, 8:1) |
| `google_imagen_flash_lite` | 1K | 1K | the 10 its model card lists |

OpenAI image models leave them unset (unpublished).

**Adapter.**
- `Model.image_sizes`, `Model.default_image_size` and `Model.aspect_ratios` are new, `None`
  by default.
- `Registry.price_for(id, input_tokens=None, conditions=())` returns the rate for one request:
  - the base price;
  - plus the highest `long_context_gt_<N>k` card when that request's input exceeds N×1000
    tokens;
  - plus any variant named in `conditions` (e.g. `image_size_4k`).

  Unknown conditions are ignored. `get_price()` is unchanged.

**Compatibility.** The current `stable` adapter (v0.4.2) loads this registry with every
model's parsed output identical (extra fields are ignored). Adapters pinned at v0.4.1
(`cbf781be`) load it the same way. `generated_at` is now 2026-10-08; v0.4.2 shipped with the
stale 2026-09-30.

## 2026-10-08 — Claude Haiku 5.5, Nano Banana 2.1 + 2 Lite, Google image prices, Sonnet 5.5 cache rate, `gpt-realtime-2.1-mini` cached audio rate (v0.4.1 → v0.4.2, facts only, no schema change)

93 models (61 chat, 1 decision, 6 embedding, 12 image_gen, 13 realtime), 71 migrations, 7 providers.

Deprecation review (2026-10-08): no status changes. Anthropic, OpenAI and Google list no
deprecation for any active id, and every OpenRouter slug resolves. Notes only:
`gemini-live-2.5-flash-native-audio` doesn't appear on Google's deprecations page.
Google lists `gemini-nano-banana-2.1` as the replacement for `gemini-3.1-flash-image`, and
`gemini-3.1-flash-lite-image` as the replacement for `gemini-2.5-flash-image` (shutdown
2027-03-15). Neither `gemini-3.1-flash-image` nor any other active image id has a shutdown
date, so `google_imagen_flash` stays `active`.

**Added**

| id | kind | api_model_id | price (USD) | source |
|---|---|---|---|---|
| `claude-haiku-5-5` | chat | `claude-haiku-5-5` | per 1M: in 0.10 · cached 0.01 · out 0.50; variant `long_context_gt_100k` 0.50 / 0.05 / 2.50 | platform.claude.com/docs/en/about-claude/pricing + /models/haiku-5-5/overview, read 2026-10-08 (released 2026-10-07) |
| `google_imagen_flash_2_1` | image_gen | `gemini-nano-banana-2.1` | per image: 1K 0.0336; `image_size_2k` 0.0504, `image_size_4k` 0.113 | ai.google.dev/gemini-api/docs/pricing + /models/gemini-nano-banana-2.1 + /image-generation, read 2026-10-08 (released 2026-10-06) |
| `google_imagen_flash_lite` | image_gen | `gemini-3.1-flash-lite-image` | per image: 1K 0.0336 (1K only) | same pages + /models/gemini-3.1-flash-lite-image (released 2026-06-30) |

**Google image models are not interchangeable.** Each one rejects or ignores settings the
others accept. The limits are in each entry's `description`:
- `imageSize`: `"512"` works only on `gemini-3.1-flash-image`. Lite is 1K only. 2.1 and Pro take 1K/2K/4K.
- Aspect ratios: 1:4, 4:1, 1:8 and 8:1 are documented for 2.1 and Flash, not for Pro (Lite unclear).
- Thinking is always on, with different levels and defaults: medium by default on 2.1, minimal on Flash and Lite.
- Grounding: Pro has no image search, and Lite has no grounding at all.
- Video input: not accepted by Pro.

The 2.1 4K price is **0.113**. Google's image-generation guide gives a 2520-token count for 4K,
which implies $0.0756, the figure some third-party write-ups quote. The pricing page bills 3780
tokens, so 0.113 is the authoritative figure.

**Fixed**
- `google_imagen_pro` and `google_imagen_flash` were `pricing: null`. They now carry Google's
  published per-image prices: `per_image` is the 1K price, plus `image_size_*` variants (open
  vocabulary, no schema change):
  - Pro: 1K 0.134, 2K 0.134, 4K 0.24
  - Flash: 512 0.045, 1K 0.067, 2K 0.101, 4K 0.151

  Consumers that read `get_price()` for these ids now get a number instead of `None`.
- `google_imagen_flash` `max_reference_images` 3 → **14**. Google allows up to 14 (10 objects +
  4 characters) on `gemini-3.1-flash-image`.
- Batch prices (50% off) and the token-level rates are recorded only in the descriptions and
  on Google's page, not as variants.

Not changed: `google_imagen_flash` keeps the alias `gemini-2.5-flash-image`. That is a
different model, not a snapshot of 3.1 Flash, but `tide_backend` maps through it. Removing it
waits for the consumer changes.

`claude-haiku-5-5` is not a drop-in for `claude-haiku-4-5`: `reasoning` is `adaptive` (no
`budget_tokens`, default effort `medium`), and `allows_temperature` is `false`. It is priced by
prompt length, which is new for a Claude model: a prompt over 100K tokens is billed at the higher
card for the whole request. That uses the new `long_context_gt_100k` condition token (open
vocabulary, no schema change). `server_web_tools: false` matches `claude-haiku-4-5`; the
docs don't name Haiku 5.5 for the dynamic-filtering web tools. `claude-haiku-4-5` stays
`active`: the deprecations page lists it Active, retirement not sooner than 2026-10-15.

**Fixed:** `claude-sonnet-5-5` `cached_input_per_1m` 0.20 → **0.10**. Anthropic prices cache
hits on Sonnet 5.5 (and Opus 5.5) at 0.05× base input, not the standard 0.1×. The entry used
the standard multiplier. Source: platform.claude.com/docs/en/about-claude/pricing +
/models/sonnet-5-5/overview, read 2026-10-08.

Re-checked, unchanged: `gpt-6.1-sol` (2 / 0.10 / 10, `long_context_gt_272k` 4 / 0.20 / 15;
developers.openai.com/api/docs/models/gpt-6.1-sol, read 2026-10-08). `claude-opus-5-5` cached 0.20.

**Fixed:** `gpt-realtime-2.1-mini` gains `cached_audio_input_per_1m: 0.30`. OpenAI prices its
cached input per axis — cached text **0.06**, cached audio **0.30** — and the entry only
carried the text figure, so a consumer billing realtime sessions from `cached_input_per_1m`
alone under-charged cached audio 5×. Source: developers.openai.com/api/docs/pricing,
read 2026-10-03. Not changed: `gemini-3.8-live` / `-extended-thinking` keep
`cached_input_per_1m: null` (Google publishes no caching row for the Live models).

## 2026-09-30 — GPT-6.1 Sol, Claude Sonnet 5.5, Google successors + deprecations, release tooling (v0.4.0 → v0.4.1, facts only, no schema change)

90 models (60 chat, 1 decision, 6 embedding, 10 image_gen, 13 realtime), 71 migrations, 7 providers.
Every figure was read from the provider's own page on 2026-09-30.

**Added**

| id | kind | api_model_id | price (USD / 1M) | source |
|---|---|---|---|---|
| `gpt-6.1-sol` | chat | `gpt-6.1-sol` | in 2 · cached **0.10** · out 10; variant `long_context_gt_272k` 4 / 0.20 / 15 | developers.openai.com/api/docs/pricing + /models/gpt-6.1-sol (released 2026-09-29) |
| `claude-sonnet-5-5` | chat | `claude-sonnet-5-5` | in 2 · cached 0.20 · out 10 | platform.claude.com/docs/en/about-claude/pricing + /models/sonnet-5-5/overview (released 2026-09-28) |
| `gemini-3.5-flash-lite` | chat | `gemini-3.5-flash-lite` | in 0.30 · cached 0.03 · out 2.50 | ai.google.dev/gemini-api/docs/pricing + /models/gemini-3.5-flash-lite (stable since 2026-07-21) |
| `gemini-embedding-2` | embedding | `gemini-embedding-2` | text in 0.20 · out 0; variants `image_input` 0.45, `audio_input` 6.50, `video_input` 12.00 | ai.google.dev/gemini-api/docs/pricing + /models/gemini-embedding-2 (stable since 2026-04-22) |

Capability notes. Neither new OpenAI/Anthropic model has the same API surface as its predecessor:
- `gpt-6.1-sol` behaves like `gpt-6-astra`, not `gpt-6-sol`: reasoning effort is `low`..`max` (no
  `none`/`minimal`), so temperature is never accepted; tool calling needs the Responses API (Chat
  Completions works without tools). Cached input is 5% of input (gpt-6-sol: 10%).
- `claude-sonnet-5-5` behaves like `claude-opus-5-5`, except thinking is on by default rather than
  always on: `thinking: {"type": "disabled"}` and manual `budget_tokens` return 400 (use
  `{"type": "between_tools"}` at low/medium/high effort). Forced `tool_choice` any/tool, `computer_20251124`
  and non-default temperature/top_p/top_k all return 400. Default effort `high`.
- `gemini-3.5-flash-lite` uses `thinking_level` (minimal default, low/medium/high), recorded as
  `google_budget` like `gemini-3.8-flash`; legacy `thinking_budget` still works but not in the same request.
- `gemini-embedding-2` has no `task_type` field; the task goes in the prompt.

**Deprecated / retired** (Google's deprecations page, ai.google.dev/gemini-api/docs/deprecations)

| model | status | migration | shutdown |
|---|---|---|---|
| `models/text-embedding-004` | active → **retired** | → `gemini-embedding-2` | 2026-01-14 (passed) |
| `gemini-3.1-flash-lite` | active → deprecated | → `gemini-3.5-flash-lite` | 2027-05-07 |
| `gemini-3.1-flash-live-preview` | active → deprecated | → `gemini-3.8-live` | none announced |
| `gemini-2.5-flash-native-audio-preview-12-2025` | active → deprecated | → `gemini-3.8-live` | none announced |

The existing chains follow: `gemini-2.5-flash` → `gemini-3.5-flash-lite`,
`gemini-2.5-flash-native-audio-preview-09-2025` → `gemini-3.8-live`.

Checked and left alone:
- `gpt-6-sol` is unchanged. OpenAI calls 6.1 Sol "the newer Sol model" but has not deprecated it.
- There is no GPT-6 Terra (`/models/gpt-6-terra` returns 404).
- `claude-sonnet-5` is now listed as legacy ("not sooner than June 30, 2027") but is not deprecated.
- Add `claude-sonnet-5` → `claude-sonnet-5-5` and `gpt-6-sol` → `gpt-6.1-sol` once they are deprecated.
- OpenAI fixed an image-encoding bug that degraded image understanding in gpt-6-sol/luna (changelog 2026-09-25).
  No registry change.
- Pre-existing mismatch: Anthropic still lists claude-opus-4-8/4-7/4-6/4-5 and claude-sonnet-4-6/4-5 as
  Active, while this registry marks them `deprecated`. Unchanged.

**Tooling.**
- `consumers.json` (gitignored; shape in `consumers.example.json`) lists the repos that pin this package.
- `scripts/consumers.py status` shows each repo's pin and whether its adapter can read `stable`.
- `scripts/update_consumers.py` rewrites every repo's pin (and vendored snapshot) to one commit. It edits
  only; nothing is committed.
- `scripts/release.py` runs the checks, refuses to strand consumers, tags `v<version>`, runs the
  promote job and verifies.
- There are project skills `/release-ai-registry` and `/update-ai-registry-consumers`.

## 2026-09-28 — `decision` kind + TypeSafe Jev 1.13 (v0.3.3 → v0.4.0, schema_minor 1 → 2)

**Promoted before the consumers were bumped.** `stable` moved to this commit on 2026-09-28 while six
consumers still pinned `9a1d738` (adapter 0.3.3). The four that fetch `stable` at runtime (tide_backend,
ndr_backend, ndr_backend_ai_assistant, tide-voice-agent) fell back to cached/packaged data until they were
re-pinned on 2026-09-30. `scripts/release.py` now refuses a promotion that would do this.

86 models (57 chat, 1 decision, 5 embedding, 10 image_gen, 13 realtime), 67 migrations, 7 providers.
Closes the 0.3.3 "shape gap" TODO, via TypeSafe's own API rather than OpenRouter.

**Schema (additive, schema_minor 2):** `kind` gains `decision`, for models that answer typed
questions about a state with probabilities and never generate text. New optional,
decision-only model fields: `question_types`, `max_request_tokens`, `max_state_question_tokens`,
`max_choice_options`, `max_score_levels`. Decision pricing reuses the token shape. The provider
`base_url` description now allows a URL alongside a `pydantic_ai_prefix` (informational there,
not an OpenAI-compatible endpoint). `validate.py` gains `check_decision`: decision models need
non-empty `question_types` and token-shape pricing, and other kinds may not carry the
decision fields.

**Adapter:** `Kind` includes `"decision"`; `Model.kind` now keeps a kind newer than the adapter
verbatim with a warning instead of rejecting the registry, so the *next* new kind will not
break 0.4.0+ consumers. **Breaking for older adapters:** every adapter before 0.4.0 (including
the `stable` one) fails to parse this registry (`literal_error` on `models.85.kind`) and
`load()` falls back to its next source. Promote only after every consumer pins 0.4.0+.
Checked: with the Jev entry removed, the older kinds read byte-identical through the `stable`
adapter and the new one. Also fixed the stale `__version__` (was `0.2.0`).

**Added provider** `typesafe`: `base_url` `https://api.typesafe.ai`, `key_env`
`TYPESAFE_API_KEY`, `pydantic_ai_prefix` `typesafe` (`pydantic-ai-slim[typesafe]`).

**Added model**

| id | kind | api_model_id | aliases | price (USD / 1M) | source |
|---|---|---|---|---|---|
| `jev-1.13` | decision | `jev-1.13.0` | `jev-latest` | in **0.042** · out **0** (output is free) · cached null | docs.typesafe.ai/models (read 2026-09-28: "$42 / $0.042" per Btok / Mtok, charged per input token) |

Limits from docs.typesafe.ai/models and /api (read 2026-09-28): 64k tokens per request (state +
all questions), 32k for state + the longest question, up to 255 options per choice, up to 10
levels per score; text-only input; endpoint `POST /v1/systemone`; `GET /v1/models` lists
aliases. `jev-preview` currently points at `jev-1.13.0` too and is not recorded (it moves ahead
of `jev-latest` whenever a preview build exists). When Jev 1.14 ships, move `jev-latest` to the
new entry. `allows_temperature: false`: Jev has no sampling parameters (pydantic-ai ignores
them rather than the API returning 400).

## 2026-09-24 — Claude Opus 5.5, GPT-6 Sol + Luna, Claude cached rates, GLM OpenRouter slug (v0.3.2 → v0.3.3, facts only, no schema change)

85 models (57 chat, 5 embedding, 10 image_gen, 13 realtime), 67 migrations. Every figure was read
from the provider's own page on 2026-09-24.

**Added** (all released 2026-09-22)

| id | kind | api_model_id | price (USD / 1M) | source |
|---|---|---|---|---|
| `claude-opus-5-5` | chat | `claude-opus-5-5` | in 4 · cached **0.20** (0.05x) · out 20 | platform.claude.com/docs/en/about-claude/pricing + /models/opus-5-5/overview |
| `gpt-6-sol` | chat | `gpt-6-sol` | in 2 · cached 0.20 · out 10; variant `long_context_gt_272k` 4 / 0.40 / 15 | developers.openai.com/api/docs/pricing + /models/gpt-6-sol |
| `gpt-6-luna` | chat | `gpt-6-luna` | in 0.10 · cached 0.01 · out 0.50; variant `long_context_gt_272k` 0.20 / 0.02 / 0.75 | developers.openai.com/api/docs/pricing + /models/gpt-6-luna |

Capability notes: `claude-opus-5-5` is `adaptive` (always on, default effort medium), no temperature;
forced tool_choice and `computer_20251124` are rejected, as on Fable 5.1. `gpt-6-sol` / `gpt-6-luna`
match `gpt-6-astra`: `openai_effort` (none..max), `responses_api`, `server_web_tools`, vision, no
temperature. There is no GPT-6 Terra. Batch/Flex (0.5x) and Fast mode (2x) tiers are not recorded,
same as for Astra.

Nothing deprecated: Anthropic lists Opus 5 and Fable 5 as legacy-but-available, and OpenAI has not
deprecated the GPT-5.6 family. Add `claude-opus-5` → `claude-opus-5-5` and `gpt-5.6-sol/-luna` →
`gpt-6-sol/-luna` migrations when they are. Note `gpt-5.6-sol`'s current rate is promotional
"at least through November 21, 2026".

**Repriced** — cached input was `null`; Anthropic publishes it (0.1x input):

| model | cached_input_per_1m |
|---|---|
| claude-opus-5 | null → **0.50** |
| claude-sonnet-5 | null → **0.20** |
| claude-haiku-4-5 | null → **0.10** |
| claude-fable-5 | null → **1.00** |

**Fixed** — `zai/glm-5.3-flash` (provider `openrouter`) was the wrong slug: OpenRouter's is
`z-ai/glm-5.3-flash` (`/api/v1/models/zai/glm-5.3-flash/endpoints` → 404, `z-ai/…` → 200).
Added `z-ai/glm-5.3-flash` in the same catalog position; the old id is `retired` with migration
`zai/glm-5.3-flash` → `z-ai/glm-5.3-flash`. ndr_backend uses the old slug in examples and tests;
update them when it bumps its pin.

**TODO (shape gap):** `typesafe/jev-1.13` (TypeSafe "Jev", OpenRouter-only, released 2026-09-18,
in 0.042 / out 0 per 1M, 32K context) is a *decision* model: it returns typed choices/probabilities,
never text, via `POST /api/alpha/decisions` (not chat completions). It needs a new `kind`, and the
adapter's `Kind` is a strict Literal — an unknown kind makes every current adapter reject the whole
registry. Path: ship an adapter that degrades unknown kinds, move consumers onto it, then add a
`decision` kind + Jev. No consumer has a decisions-API client today.

## 2026-09-22 — September 2026 launches: Fable 5.1, GPT-6 Astra, GPT Image 2.5, Gemini 3.8, GPT Realtime 2.1 Mini (v0.3.1 → v0.3.2, facts only, no schema change)

### Addendum 2026-09-22 — `gpt-realtime-2.1-mini` (v0.3.2, facts only)

81 models (13 realtime). One addition, read from developers.openai.com/api/docs/pricing on 2026-09-22:

| id | kind | api_model_id | price (USD / 1M) |
|---|---|---|---|
| `gpt-realtime-2.1-mini` | realtime | `gpt-realtime-2.1-mini` | audio 10 / 20 · text 0.6 / 2.4 · cached 0.06 (text; cached audio is 0.30 — the schema has one cached axis, we keep the text figure) |

Not added: `gpt-live-1` (GA 2026-09-10) bills the voice layer at **$0.05/min** plus a separately
billed backend model — a per-minute pricing shape the schema cannot express. Add once a
`per_minute` shape (or a `duplex` kind) exists. Also noted: Gemini 3.8 Live defaults to
NON_BLOCKING function calls (server side); consumers using livekit-plugins-google should pin
`tool_behavior=BLOCKING` (livekit/agents#7302).

80 models (53 chat, 5 embedding, 10 image_gen, 12 realtime). Seven additions, nothing deprecated or
repriced. Every figure below was read from the provider's own page on 2026-09-16.

| id | kind | api_model_id | price (USD / 1M) | source |
|---|---|---|---|---|
| `claude-fable-5-1` | chat | `claude-fable-5-1` | in 10 · cached **0.25** (0.025x, unlike every other Claude) · out 50 | platform.claude.com/docs/en/about-claude/pricing |
| `gpt-6-astra` | chat | `gpt-6-astra` | in 10 · cached 1 · out 50; variant `long_context_gt_272k` 20 / 2 / 75 | developers.openai.com/api/docs/models/gpt-6-astra + /pricing |
| `openai_gpt_image_2_5_sunburst` | image_gen | `gpt-image-2.5-sunburst` (alias snapshot `-2026-09-08`) | `null` — see below | developers.openai.com/api/docs/models/gpt-image-2.5-sunburst |
| `openai_gpt_image_2_5_flare` | image_gen | `gpt-image-2.5-flare` (alias snapshot `-2026-09-08`) | `null` — see below | developers.openai.com/api/docs/models/gpt-image-2.5-flare |
| `gemini-3.8-flash` | chat | `gemini-3.8-flash` | in 0.75 · cached 0.075 · out 3.75 through 2026-12-31; variant `from_2027-01-01` 1.5 / 0.15 / 7.5 | ai.google.dev/gemini-api/docs/pricing (GA 2026-09-02 per changelog) |
| `gemini-3.8-live` | realtime | `gemini-3.8-live` | audio 3 / 12 · text 0.75 / 4.5 · cached `null` (not published) | same pricing page (GA 2026-09-15 per changelog) |
| `gemini-3.8-live-extended-thinking` | realtime | `gemini-3.8-live-extended-thinking` | same as `gemini-3.8-live` | same |

Capability notes: `claude-fable-5-1` is `adaptive` reasoning, no temperature, thinking always on;
`gpt-6-astra` is `openai_effort` (low..max), `responses_api` + `server_web_tools`, no temperature
(reasoning model, like the 5.6 family); `gemini-3.8-flash` is `google_budget` (thinking_level low/medium/high,
`minimal` rejected) and **`allows_temperature: false`** because Google deprecated `temperature`/`top_p`/`top_k`
on 2026-07-21 — the older Gemini entries keep `true` untouched; the two 3.8 Live models carry the 30-voice
TTS set of `gemini-3.1-flash-live-preview` (the Live guide says native-audio models take any TTS voice),
`modalities: ["AUDIO"]`, `reasoning: none` (3.8 Live rejects `thinking_level`; Extended Thinking reasons
on its own with no knob).

**TODO (shape gap, not a missing fact):** the GPT Image 2.5 pair is token-priced — text in $5 (cached $1.25),
image in $8 (cached $2), image out $30 per 1M, identical to GPT Image 2 — but `image_pricing` only expresses
`per_image`, and OpenAI publishes no per-image figure for 2.5. The rates are recorded verbatim in each
entry's `description`; expressing them needs an additive `image_token_pricing` shape (schema_minor 2).

Not touched on purpose: `gemini-3.1-flash-live-preview`, `gemini-3.5-flash`, `gemini-3.1-pro-preview`
stay `active` — Google's changelog announces no shutdown for them; Gemini 3.6/3.7 Flash and 3.5 Flash-Lite
(GA July/August 2026) are still absent and can follow in the next facts pass. tide_backend consumers:
`openai_gpt_image_2_5_*` need an `_OPENAI_IMAGE_INPUT_API` overlay row ("edits") and a `model_pricing` row.

## Unreleased — GPT-5.6 family repriced + cached-input prices (facts only, no schema change)

Verified against developers.openai.com/api/docs/pricing (fetched 2026-08-31, Standard tier):

| model | input | cached input | output |
|---|---|---|---|
| gpt-5.6-sol | 5.00 → **4.00** | null → **0.40** | 30.00 → **20.00** |
| gpt-5.6-terra | 2.50 → **2.00** | null → **0.20** | 15.00 → **12.00** |
| gpt-5.6-luna | 1.00 → **0.20** | null → **0.02** | 6.00 → **1.20** |

The previous input/output rates predated OpenAI's 2026-07-30 price cut. Cached input is
10% of input, as on every GPT-5.x model. Caveat from the page itself: gpt-5.6-sol's rate
is labelled promotional, "available at least through November 21, 2026" — re-check it then.

## Unreleased — `server_web_tools` audited for OpenAI + Z.ai (facts only, no schema change)

`server_web_tools` was `false` on every non-Anthropic chat model even though OpenAI's
Responses API exposes the built-in `web_search` tool and Z.ai exposes a server-side
`web_search` tool. Now `true` on: gpt-5.6-sol / -terra / -luna, gpt-5.5, gpt-5.4 (+mini,
+nano), gpt-5.3, gpt-5.2, gpt-5.1, gpt-5 (+mini, +nano), o3, o4-mini, gpt-4.1 (+mini)
— per OpenAI's web-search guide (Responses `web_search`; the 4o family only had it via the
retired `*-search-preview` variants, so 4o stays `false`; pro variants left `false` pending
verification) — and glm-5.3-flash (Z.ai `tools: [{type: "web_search"}]`, a different wire
shape than OpenAI's, noted in its description). Consumers that need the OpenAI shape must
still check `responses_api` alongside this flag. Sources: developers.openai.com
tools-web-search guide + pricing (reasoning models $10/1k calls + content tokens;
non-reasoning $25/1k calls), docs.z.ai guides/tools/web-search.

## 2026-08-30 — the `realtime` kind (v0.3.0, schema 1.1)

73 models (50 chat, 5 embedding, 8 image_gen, **10 realtime**), 66 migrations, 6 providers.
Additive only: no existing model's facts changed, and `models_by_kind("chat")`,
`("embedding")` and `("image_gen")` are byte-identical to the previous `stable`.

**Why** — tide-voice-agent's model facts were quadruplicated (its `model_factory.py`
defaults + voice sets, its admin dropdown, its usage tracker's fallback pair, and
tide_backend's 10 "registry-excluded" realtime pricing literals). Registry-excluded is no
longer true: realtime models now live here like every other kind.

**Schema — additive, `schema_minor: 1`**

- `kind` gains `"realtime"` (the enum already listed it; nothing used it).
- New `pricing` shape `realtime_pricing`: `audio_input_per_1m`, `audio_output_per_1m`,
  `text_input_per_1m`, `text_output_per_1m`, `cached_input_per_1m`, plus optional
  `cached_audio_input_per_1m`. USD per 1M tokens, like every other rate here. Audio and
  text bill on separate axes, so the chat shape cannot express these models.
- New optional model field `modalities` (session modality tokens, spelled as the provider
  wants them). `voices` already existed and is now mandatory-non-empty for realtime.
- New optional top-level `schema_minor` — the MINOR counter for additive changes.
  `schema_version` stays the MAJOR integer `1` **on purpose**: adapters (this one included)
  type it as `int`, so a fractional `1.1` would have stopped every already-pinned consumer
  from loading a refreshed snapshot. Older adapters ignore `schema_minor` and `modalities`
  outright (`extra="ignore"`).

**Adapter** — `Pricing` gains the four realtime rate fields, `cached_audio_input_per_1m`
and an `is_realtime` property; `Model` gains `modalities`; `RegistryData` gains
`schema_minor` (defaults to 0). Every field stays optional, so old snapshots load unchanged
and a consumer reading only the chat axis sees `None`, never an error.

**Added — realtime** (id → migration; rates USD per 1M)

| id | status | audio in/out | text in/out | cached in |
|---|---|---|---|---|
| `gpt-realtime-2.1` | active | 32 / 64 | 4 / 24 | 0.40 |
| `gpt-realtime-2` → `gpt-realtime-2.1` | deprecated | 32 / 64 | 4 / 24 | 0.40 |
| `gpt-realtime-1.5` → `gpt-realtime-2` | deprecated | 32 / 64 | 4 / 16 | 0.40 |
| `gpt-audio-1.5` | active | 32 / 64 | 4 / 16 | 0.40 |
| `gpt-4o-realtime-preview` → `gpt-realtime-2.1` | deprecated | 40 / 80 | 2.50 / 10 | 2.50 |
| `gpt-4o-mini-realtime-preview` → `gpt-realtime-2.1` | deprecated | 10 / 20 | 0.15 / 0.60 | 0.30 |
| `gemini-3.1-flash-live-preview` | active | 3 / 12 | 0.75 / 4.50 | 3 |
| `gemini-live-2.5-flash-native-audio` | active | 3 / 12 | 0.50 / 2 | 3 |
| `gemini-2.5-flash-native-audio-preview-12-2025` | active | 3 / 12 | 0.50 / 2 | 3 |
| `gemini-2.5-flash-native-audio-preview-09-2025` → `-12-2025` | deprecated | 3 / 12 | 0.50 / 2 | 3 |

`gpt-realtime-1.5` migrates through `gpt-realtime-2` to `gpt-realtime-2.1`; both stay
**deprecated, not retired** — house rule: deprecated ids remain callable verbatim.

**Source of the prices** — tide_backend `app/ai_token_ledger/seed_pricing.py`'s realtime
literal rows (`*_usd_per_1m`, verified against the OpenAI and Google pricing pages on the
dates noted in that file), copied 1:1: that file was rescaled to per-1M in migration
`airates1m01`, so it already publishes the unit this registry uses — no conversion. Google
Live has no cache discount (context caching is "Not available" on the Live API); the seeder
sets cached input to the full audio input rate and that is what is recorded here. No rate
the seeder lacks was invented: `cached_audio_input_per_1m` is absent everywhere.

**Voices / modalities** — copied verbatim from tide-voice-agent `agent/model_factory.py`
(OpenAI's 12, Google's 30) and its realtime-session calls (`["text","audio"]` /
`["AUDIO"]`).

**Careful, billers** — `get_price(id)` applies migrations, so it returns the *successor's*
rates for a deprecated id (`get_price("gpt-realtime-1.5")` gives Realtime 2.1's $24 text
output, not its own $16). A biller charging a deprecated id verbatim must read
`registry.get(id).pricing`. Pre-existing behavior, newly consequential now that deprecated
realtime ids stay selectable.

**Validation** — `validate.py` gains the realtime invariants: voices non-empty, pricing on
the realtime axes only, and no audio/text rate keys on a non-realtime model.

## 2026-08-30 — tide_reel coverage (v0.2.1)

63 models (50 chat, 5 embedding, 8 image_gen), 61 migrations, 6 providers. Additive only:
no existing model's facts changed. `schema_version` stays 1.

**Why** — `tide_reel` (TideReel desktop editor) adopted the registry; its hand-written
alias/mapping tables carried 12 ids the registry did not know, which would have made them
resolve as "unknown" and silently reprice/reroute. All 12 are now deprecated entries with
migrations, so every id a TideReel install can hold resolves to a live successor.

**Source** — `tide_reel/tidereel/models.py` (`anthropic_mappings`, `openai_mappings`,
`_LEGACY_REASONING_OPENAI_IDS`, `EMBEDDING_MODELS`) as of `8db34cc`.

**Added — chat** (id → migration)

- `gpt-5.4-pro` → `gpt-5.6-sol` — Responses API, openai_effort
- `gpt-5.3` → `gpt-5.4`, `gpt-5.2` → `gpt-5.4`, `gpt-5.2-pro` → `gpt-5.5` (migrations for
  the last two pre-existed; the model entries did not)
- `o4-mini` → `gpt-5.6-luna` — rejects temperature, Responses API
- `claude-opus-4-7` → `claude-opus-4-8` (adaptive thinking, no temperature)
- `claude-opus-4-5`, `claude-opus-4-1`, `claude-opus-4` → `claude-opus-4-8` (token budget)
- `claude-sonnet-3-7` → `claude-sonnet-5` (api id `claude-3-7-sonnet-20250219`)
- `claude-haiku-3-5` → `claude-haiku-4-5` (api id `claude-3-5-haiku-20241022`, no reasoning)

**Added — embedding**

- `text-embedding-ada-002` → `text-embedding-3-small` (dimension-compatible successor)

**Pricing** — all 12 land unpriced (`pricing: null`). TODO: backfill list prices for the
legacy OpenAI/Anthropic tiers from a provider price page; none was quoted by the source repo.

**Note on dated api ids** — TideReel pins dated snapshot ids for some models
(`gpt-5.1-2025-11-13`, `claude-opus-4-5-20251101`, …). Those stay an app-local policy
overlay in `tidereel/models.py`; the registry keeps the undated canonical `api_model_id`
so other consumers are unaffected.

## 2026-08-29 — tide_backend coverage + price backfill (v0.2.0)

51 models (39 chat, 4 embedding, 8 image_gen), 52 migrations, 6 providers. Additive only:
no existing active model's facts changed. `schema_version` stays 1.

**Why** — `tide_backend` model ids could resolve only partially. Every chat and image id it
can select or has priced now exists in the registry, so a consumer can resolve any stored
`tide_backend` model id to a live successor.

**Sources**

- `tide_backend/app/ai_token_ledger/seed_pricing.py` — the literal `default_pricing` rows.
  Its `*_eur_per_1k` columns are USD **per 1k tokens** despite the name; the `$ … / 1M`
  comments confirm the per-1M figures used here (rate × 1000).
- `tide_backend/app/ai_utils/model_resolver.py` — `DEFAULT_MODEL_BY_OPERATION` (all four
  targets, `gpt-5.4{,-mini,-nano}`, already present and priced).
- `tide_backend/app/fic/autofattura_extraction.py` — `AVAILABLE_MODELS` (all ids were
  already covered as models or migration keys).
- `tide_backend/app/ai_image_gen/clients/{openai_client,google}.py`, `image_router.py` —
  the image ids the clients accept.

**Added — chat** (id → status / migration)

- `gpt-5` → deprecated / `gpt-5.4` — 1.25 / 10
- `gpt-5.1` → deprecated / `gpt-5.4` (migration pre-existed) — 1.25 / 10
- `gpt-5-mini` → deprecated / `gpt-5.4-mini` (migration pre-existed) — 0.25 / 2
- `gpt-5-nano` → deprecated / `gpt-5.4-nano` (migration pre-existed) — 0.05 / 0.40
- `gpt-4` → retired / `gpt-5.6-terra` — 30 / 60
- `gpt-4-turbo` → retired / `gpt-5.6-terra` — 10 / 30
- `gpt-3.5-turbo` → retired / `gpt-5.6-luna` — 0.50 / 1.50
- `o1` → retired / `gpt-5.6-sol` — 15 / 60
- `o1-mini` → retired / `gpt-5.6-luna` — 1.10 / 4.40
- `o3-mini` → retired / `gpt-5.6-luna` — 1.10 / 4.40
- `claude-sonnet-4-5-thinking` → deprecated / `claude-sonnet-5` — pricing `null`, see TODO

`gpt-4` / `gpt-3.5-turbo` / `o1-mini` / `o3-mini` are text-only (`vision: false`); every
retired OpenAI id above is marked `needs_pdf_rasterization: true`. The five retirements
mirror `seed_pricing.py`'s "shutdown 2026-10-23" block (`is_active: False` there).

**Added — image_gen** (all `pricing: null`, see TODO)

- `gpt-image-1` → retired / `openai_gpt_image_2`
- `gpt-image-1-mini` → deprecated / `openai_gpt_image_2` (still callable; active in tide_backend)
- `dall-e-3` → retired / `openai_gpt_image_2` — `max_reference_images: 0`
- `dall-e-2` → retired / `openai_gpt_image_2` — `max_reference_images: 0`

**Aliases** — `nano-banana-pro` on `google_imagen_pro` and `nano-banana` on
`google_imagen_flash`, the bare keys `tide_backend`'s Google client maps to
`gemini-3-pro-image-preview` / `gemini-2.5-flash-image`.

**Price backfill** — 17 → 27 priced. Every new figure comes from a `seed_pricing.py` row;
none was interpolated. No *existing* `null` could be filled: none of the still-unpriced
registry models (`gpt-4.1`, `gpt-4.1-mini`, `claude-opus-4-8`, `claude-opus-4-6`,
`claude-sonnet-4-6`, the Gemini chat models, the OpenRouter models, the embeddings, the
image models) appears in `seed_pricing.py` at all. Rows that *were* already covered agree
with the registry exactly (`gpt-5.5` 5/30 + 0.5 cached, `gpt-5.4` 2.5/15, `gpt-5.4-mini`
0.75/4.5, `gpt-5.4-nano` 0.2/1.25, `gpt-4o` 2.5/10, `gpt-4o-mini` 0.15/0.6, `o3` 2/8,
`claude-sonnet-4-5` and `claude-sonnet-4` 3/15, `claude-haiku-4-5` 1/5) — nothing changed.

TODO — `pricing: null` until a verified figure is found (in addition to the seed-entry list
below, which still stands):

- `claude-sonnet-4-5-thinking`. `seed_pricing.py` carries 6 / 22 for it, but that is
  tide_backend's *blended* internal rate for a thinking run, not an Anthropic list price —
  Anthropic bills extended thinking at Sonnet 4.5's 3 / 15 with reasoning billed as output.
  Recording 6 / 22 as a list price would be wrong, so the field stays `null`.
- All 8 image models. `seed_pricing.py` prices images in internal `fixed_credits`
  (EUR credits incl. margin: 1.50 / 0.32 / 0.45 / 1.50), not USD per image, and its
  `nano-banana-pro` row is a per-token rate (0.002 / 0.012 per 1k) rather than a per-image
  one. Neither maps onto `per_image`.

**Excluded by design** — realtime/audio/video ids stay app-local and are deliberately not
in the registry: `gpt-realtime-{1.5,2,2.1}`, `gpt-audio-1.5`, `gpt-4o{,-mini}-realtime-preview`,
`gemini-3.1-flash-live-preview`, `gemini-live-2.5-flash-native-audio`,
`gemini-2.5-flash-native-audio-preview-{09,12}-2025`, and the commented-out `sora-2{,-pro}`
rows.

## 2026-08-29 — initial seed (schema_version 1)

First `stable`. 36 models (28 chat, 4 embedding, 4 image_gen), 40 migrations, 6 providers.

**Seeded from**

- `tide_share/services/sidecar/tide_share/models.py` — the 21 active models (14 chat,
  4 embedding, 3 image_gen) verbatim and in catalog order, with their capability facts
  (`reasoning`, `allows_temperature`, `responses_api`, `server_web_tools`) and all 27
  `MODEL_MIGRATIONS`; providers from `PROVIDERS` (`key_env` = upper-cased `key_attr`).
- `tide_share/.../image_gen/model_config.py` — image `api_model_id`s
  (`gemini-3-pro-image`, `gemini-3.1-flash-image`, `gpt-image-2`) and
  `max_reference_images` (14 / 3 / 16).
- `ndr_backend/app/fic/autofattura_extraction.py` — its extra chat ids as `deprecated`,
  each with a migration. `needs_pdf_rasterization` mirrors its `_extract_with_openai`
  branch (`model_id.startswith("gpt-5")` ingests PDFs natively): true only for
  `gpt-4.1`, `gpt-4.1-mini`, `gpt-4o`, `gpt-4o-mini`, `o3`.
- `ndr_backend/app/ai_image_gen/model_registry.py` — its image keys folded in as aliases
  (`google/nano-banana-pro`, `gemini-3-pro-image-preview`, `google/nano-banana`,
  `gemini-2.5-flash-image`, `openai/gpt-image-2`); `gpt-image-1.5` added as `retired`
  with `gpt-image-1.5` → `openai_gpt_image_2` (and the same for `openai/gpt-image-1.5`).
- `tide_backend/app/ai_token_ledger/seed_pricing.py` — USD prices from the entries whose
  comments state a per-1M figure.

**Pricing** — 17 models priced, 19 `null`. No number was invented.

Verified: `claude-opus-5` 5/25, `claude-sonnet-5` 2/10, `claude-haiku-4-5` 1/5,
`claude-fable-5` 10/50, `gpt-5.6-sol` 5/30, `gpt-5.6-terra` 2.5/15, `gpt-5.6-luna` 1/6,
`glm-5.3-flash` 0.15/0.50 with 0.03 cached input, `gpt-5.5` 5/30 (0.5 cached),
`gpt-5.4` 2.5/15, `gpt-5.4-mini` 0.75/4.5, `gpt-5.4-nano` 0.2/1.25, `gpt-4o` 2.5/10,
`gpt-4o-mini` 0.15/0.6, `o3` 2/8, `claude-sonnet-4` 3/15, `claude-sonnet-4-5` 3/15.

TODO — `pricing: null` until a verified figure is found:

- Google chat: `gemini-3.1-pro-preview`, `gemini-3.5-flash`, `gemini-3.1-flash-lite`
- OpenRouter: `moonshotai/kimi-k3`, `deepseek/deepseek-v4-pro`, `zai/glm-5.3-flash`
  (incl. any DeepSeek off-peak rate, which belongs in `pricing.variants`)
- All 4 embedding models
- All 4 image_gen models (`seed_pricing.py` carries only internal credit placeholders,
  not USD per-image list prices)
- `gpt-4.1`, `gpt-4.1-mini`, `claude-opus-4-8`, `claude-opus-4-6`, `claude-sonnet-4-6`

**Notes**

- `pricing` gained optional `effective_from` and `variants` (conditional rates keyed by an
  open-vocabulary `condition`). No seeded model uses `variants` yet — nothing verified.
  GLM-5.3-Flash's cached-input rate is an always-on rate, so it sits in base
  `cached_input_per_1m`.
- ndr_backend lists `claude-sonnet-4-5` with `model_id: claude-sonnet-4-5-20250514`, which
  is not the real dated id. The registry uses `claude-sonnet-4-5-20250929` as the
  `api_model_id` and maps the incorrect string via `migrations`, so ndr keeps working.
- Realtime/audio and video models (`gpt-realtime-*`, `sora-*`, Gemini Live) and the
  pre-`gpt-4o` OpenAI lineup in `seed_pricing.py` are deliberately out of scope: no
  consumer of this registry references them.
