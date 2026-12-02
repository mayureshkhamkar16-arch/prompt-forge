# 07 — Image, video, music, voice AI prompts (as_of 2026-12-02)
Part 1 (Role) becomes **Intent/brief**; Part 2 = subject/scene/style references; Part 3 = reference images/example clips (if supported); Part 4 = "avoid/failure" (via the tool's exclude field, not negative prose where unreliable); Part 5 = parameters at the end. Verified: ElevenLabs v3 official page; Higgsfield DoP/Soul help center. Midjourney, Suno, Veo/Runway/Kling/Luma comparisons = third-party guides (REPORTED). Sora 2 = **DEPRECATED** (OpenAI retired the product 2026-04-26); legacy notes kept at the end only to help migrate old prompts. Rule IDs `MD-xx`.

## 2026-12 landscape at a glance (REPORTED, verify before committing a workflow)
| Tier | Model | Strength | Watch-out |
|---|---|---|---|
| Premium quality | **Veo 3.1** (Google) | Native synced audio + dialogue, best temporal consistency | Highest cost; strict safety; lip-sync degrades past ~4 s dialogue |
| Controllability | **Runway Gen-4.5** | Motion brush, Act-One performance capture, character consistency | Shorter clips; UI-heavy, less prose-steerable |
| Value | **Kling 3.0** | Cheapest usable tier, strong physics | Occasional prompt drift on long shots |
| Keyframes | **Luma Ray 2 / Dream Machine** | Start/end frame anchoring | Needs good keyframes; mid-motion can smear |
| Cinematic camera | **Higgsfield** (aggregator, Soul 2.0 / DoP / Cinema Studio) | Preset-driven director-of-photography moves, 35+ models in one UI | Preset carries most of the look — prompt is secondary |
| Fast / cheap | **Pika 2.2**, **Minimax Hailuo 02** | Social reels, quick iteration | Lower fidelity, weaker audio |
| Legacy | ~~Sora 2 / Sora 2 Pro~~ | — | Product retired 2026-04-26; migrate workflows |

## Universal media rules
- MD-01 Fill every slot or the tool fills it generically: subject, setting, style, lighting, composition/camera, mood, technical (+ motion, camera move, duration, audio for video). (REPORTED)
- MD-02 Concrete visible details beat adjectives; contradictory adjectives cancel out. (A for Sora; REPORTED others)
- MD-03 Put parameters/settings in the API/UI, not prose, when they exist (Sora seconds/size; MJ `--ar`).
- MD-04 Iterate one controlled change at a time ("editing is for nudging, not gambling" — OpenAI, A).
- MD-05 Legal/safety: no real-person likeness without consent, no copyrighted characters or living-artist style cloning requests, label AI media where the platform/law requires (IT Rules AI-labelling in India — see `docs-master`).
- MD-06 Image-to-video usually beats text-to-video for fidelity: lock the first frame first (REPORTED).

## Midjourney (V8.x per third-party guide Sep 2026 — REPORTED; check docs.midjourney.com)
- Order: subject → details → context/setting → style/mood → technical camera terms → **parameters last** (earlier words weigh more). 30–150 tokens ideal. Natural-language sentences beat keyword stacks ("8k masterpiece" hurts).
- Params: `--ar`, `--stylize/--s` 0–1000 (def 100), `--chaos` 0–100, `--weird` 0–3000, `--raw`/`--style raw`, `--no`, `--sref/--sw`, `--p`, `--hd`, `--seed` (≈99% similar not exact). V8: Edit Model replaces Omni/Character reference; `--q`, `--cref` unsupported; `--oref` V7 only (REPORTED).
- Text in image: put exact text in "quotes", ≤4 words.
Template: `{{subject + action}}, {{environment}}, {{lighting}}, {{lens/composition}}, {{style/medium}}, {{mood}} --ar {{16:9}} --s {{…}} --no {{…}}`

## Flux / Stable Diffusion / DALL·E-style (UNVERIFIED specifics)
Descriptive natural-language captions; SD-family also use weights and negative prompt fields; state aspect ratio in API fields. Test seeds.

## Veo 3.1 (Google, premium — REPORTED unless cited otherwise)
- Anatomy: style line → scene paragraph → cinematography block (shot/lens/move) → action beats with seconds → **audio block named explicitly** (ambient, SFX, dialogue in quotes with delivery) → palette/mood → settings.
- 60–120 words for audio-heavy shots; ~8 s clips best; keep each line of dialogue ≤4 s or lip-sync drifts; 3–5 palette colors; one camera move per shot.
- Native 4K path exists on some surfaces; confirm on the Gemini / Vertex AI page before committing. Safety is strict — no real-person likeness, no copyrighted characters.
- Strength: synced dialogue + ambient, best temporal consistency. Weakness: cost, strict content filter.

## Runway Gen-4.5 (REPORTED)
- Keep the text prompt short; drive detail through UI: motion brush, camera panel, Act-One (performance capture), character references.
- Character consistency is its edge; lock a reference image per character.
- One motion-brush zone per subject; name the camera move in words *and* set it in the panel so they don't fight.

## Kling 3.0 (REPORTED, value pick)
- 30–80 words. Describe physics action step by step with verbs, not adjectives ("the glass tips, water arcs left, hits the table"). Strong on real-world physics and human motion.
- Free tier + lowest per-video cost, so iterate many seeds instead of over-prompting one.
- Known weakness: prompt drift on >8 s shots; split and stitch.

## Luma Ray 2 / Dream Machine (REPORTED)
- Keyframe-first: supply a crisp start frame (and end frame for a known destination). Prompt describes the transition, not the look (that is in the frames).
- Best for "A → B" shots; weaker on free-form motion.

## Higgsfield (aggregator — Soul 2.0 / DoP / Cinema Studio / WAN camera — REPORTED, help-center VERIFIED for structure)
- **It is a studio, not a single model.** 35+ models under one UI; the **preset carries most of the look** — picking the right preset matters more than prose. If motion is off, change preset or category before rewriting the prompt.
- **Soul 2.0** (image, cinematic realism): each model has its own Soul ID; a face trained for Soul 2.0 is not shared with original Soul or Soul Cinema. Pricing changes often — check the live page.
- **DoP** (image-to-video, appears as "Higgsfield Standard"): first-frame keyframe + preset defines camera logic/effect. A sharp, well-composed keyframe is the single biggest quality lever.
- **Cinema Studio** (text-to-video, cinematic): longer-form, scene-level control.
- **WAN camera control**: explicit director-of-photography moves applied on top of an existing clip.
- Prompt shape (Higgsfield's own guidance): write a **brief**, not a keyword stack — subject · action · location · lighting · camera style · mood · colour palette · output format. Constraints at the end.
- Legal: no real people, no copyrighted characters; AI label where platform/law requires.
- Gold example of a preset-driven image-to-video prompt in `gold/gold-prompts.md` (Reel, 9:16).

## Pika 2.2, Minimax Hailuo 02, Grok video (REPORTED, fast/cheap tier)
- Short prompts, iterate on seeds, social-first aspect ratios (9:16). Lower fidelity, weaker audio — pair with external audio.

## Universal video rules (apply to every model above)
- Camera vocabulary: ECU/CU/MCU/MS/WS/EWS; static, pan, tilt, dolly, truck, pedestal, orbit, handheld, steadicam, crane, drone, rack focus, Dutch angle; **max 1–2 moves per clip**.
- Known hard across all models (2026-12): hands holding objects, legible text across frames, multi-character choreography, cross-clip continuity → plan a shot list in `motion-master`.
- Image-to-video usually beats text-to-video for fidelity: lock the first frame first (MD-06).
- Prefer stitching short clips (4–8 s each) over one long prompt.

Universal video template:
`STYLE → SCENE → SUBJECT+ACTION (beats with seconds) → CAMERA (shot/lens/move) → LIGHT+PALETTE → AUDIO (ambient, SFX, dialogue "…") → NEGATIVE/avoid → settings (size, seconds)`.

## Legacy: Sora 2 / Sora 2 Pro (DEPRECATED 2026-04-26)
OpenAI retired the Sora product on 2026-04-26; the API was removed shortly after. Only kept here to help migrate old prompts. The anatomy (style → scene → cinematography → beats → dialogue → sound) still ports cleanly to **Veo 3.1** for audio-first work or **Higgsfield Cinema Studio** for cinematic shots. Do not scaffold new work on Sora.

## Suno (V5.5 per third-party guide May 2026 — REPORTED; features change without notice)
- Style field order: genre → subgenre → tempo/energy → key instruments → vocal style → production quality → mood; 4–7 descriptors; primary genre first; max 2–3 blended genres; era marker.
- Lyrics: bracket meta-tags on own lines: `[Intro] [Verse 1] [Pre-Chorus] [Chorus] [Bridge] [Outro] [Instrumental Break] [Guitar Solo] [Spoken Word] [Fade Out]`; number repeated sections; descriptors after colon.
- Don't: artist names, mixing jargon, exact BPM, negative phrases in Style (use Exclude field), assume a `[no vocals]` tag exists (use Instrumental toggle + `[Instrumental]` + exclude "vocals").
- Copyright/safety: avoid copying existing lyrics/artist voices; for commercial use check plan terms (`motion-master` music rules).

## ElevenLabs v3 (official page VERIFIED, A; v3 labelled alpha on that page)
- Audio tags in square brackets: delivery `[whispers] [sighs] [laughs] [excited] [sarcastic] [curious] [crying]`; sounds `[applause] [gunshot]…`; experimental `[accent]`, `[sings]` (inconsistent). Tags must fit the voice.
- Stability: Creative (expressive, hallucination-prone) / Natural (balanced) / Robust (stable, less tag-responsive). For heavy tags use Creative/Natural.
- Punctuation: ellipses add pauses, CAPS add emphasis. Very short prompts are inconsistent; >250 characters recommended for experimentation. Voice choice is the biggest factor; IVC/designed voices recommended over PVC for v3. Multi-speaker: `Speaker 1:`/`Speaker 2:` + distinct voices.
- Use the connected ElevenLabs tools (`creative_get_model_guide`, `creative_list_voices`) for live voice IDs; never guess a voice_id.
Voice template: `[delivery tag] sentence with natural punctuation… [pause tag] next sentence`; spell out brand names and loanwords phonetically; for non-English scripts, test both the native script and a Latin-transliterated form against the chosen voice and keep whichever sounds correct.

## Output contract for media prompts
Deliver: (1) main prompt, (2) 2 variations (safer / bolder), (3) parameters/settings line, (4) negative/exclude line, (5) what to change if wrong (3 one-line fixes).
