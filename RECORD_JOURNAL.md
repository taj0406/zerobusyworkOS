# Record Journal — ZeroBusyWorkOS

## 2026-12-13
- **Stage 1:** Installed `tashfeenahmed/freellmapi` in `freellmapi/` (gitignored), bound to `127.0.0.1:3001`, enabled encrypted local SQLite (`freeapi.db`) with `ENCRYPTION_KEY` in `.env.local`.
- **Stage 2:** Built `freellmapi/client/dist` (`http://127.0.0.1:3001/` HTTP 200), verified `/v1/chat/completions` (`model: "auto"`), created `mac-page1/{scripts,voice,diagrams,renders}` and `pipeline/` blueprints, and initialized Git remote `origin` -> `https://github.com/taj0406/zerobusyworkOS.git`.

## 2026-12-14 — Stage 3: MAC-001 Production & Render
- **Asset:** `MAC-001` (Leads pillar — "You don't have a lead problem. You have a memory problem.")
- **Voice:** `edge-tts` (`en-US-AndrewNeural`), 40.512s narration + `subtitles.vtt` cues.
- **Visuals:** 5-act Vox-style light editorial sequence (`#FAF8F5` warm paper dot-grid, `#FFFFFF` cards, `#FACC15` highlighter sweeps, `#111827` ink, 0 faces, 0 characters).
- **Render:** Sequential Chrome headless keyframe snapshots inspected -> `FFmpeg` export to `mac-page1/out/MAC-001/MAC-001.mp4` (923KB, 1080x1920, excluded from Git) -> temp PNG/HTML files cleaned.

## 2026-12-14 — MAC-001 v2 Upgrade (Conversational + Progressive Motion + SFX)
- **Script & CTA:** Rewrote in direct conversational language; replaced "Link in bio" with keyword DM CTA (`DM me the word "OS" and I'll send you the link`).
- **Voiceover:** `en-US-AndrewMultilingualNeural` (`--rate=+4%`), 41.064s + `subtitles.vtt`.
- **Visuals & SFX:** 16 progressive voice-synced beats with subtle zoom, synthesized WAV SFX (`whoosh`, `pop`, `tick`, `chime`) mixed under narration via `FFmpeg`, exported to `mac-page1/out/MAC-001/MAC-001.mp4` (1.1MB), temp files cleaned.

## 2026-12-14 — System Upgrade: GSAP + LottieFiles Motion Spec & Exclusion List
- **FreeLLMAPI:** Verified silent background service on `http://127.0.0.1:3001/v1/models` (HTTP 200, 345 models).
- **Installed Skills:** Cloned `greensock/gsap-skills` and `LottieFiles/motion-design-skill` into `~/Services/skills/` and wired 80–1200ms duration tables, natural easing, staggers, and 3-layer motion into `mac-page1/MOTION_SPEC.md`.
- **Permanent Exclusion List (Never Install/Use):** `youtube-agent-skill`, `Remotion`, `gongnyang/reelforge`, `teardown`, `anatomy-reveal-skill`, `WebGL-Fluid-Simulation`, `spark`, `img2threejs`, `three.quarks`, `cinetic`, `huashu-motion`, `huashu-art-motion`, `openfilm`, `motion-canvas`, `manim`, `mg-styles-15`, `rea-video`, `Real-ESRGAN`.

## 2026-12-14 — MAC-001 v3 Upgrade (3-Layer GSAP + Motion Design + 5-SFX Mix)
- **Motion:** 21 progressive 3-layer beats (primary entrance + secondary `#FACC15` sweep/bar + ambient dot-grid drift & camera scale `1.00 -> 1.045`) synced to `subtitles.vtt`.
- **SFX:** 5 synthesized WAVs (`whoosh`, `pop`, `tick`, `settle`, `chime`) mixed under `narration.mp3` via `FFmpeg`.
- **Output:** `mac-page1/out/MAC-001/MAC-001.mp4` (1.3MB, 1080x1920, 41.06s); temp frames/WAVs cleaned.

## 2026-12-14 — MAC-001 Comment CTA Update
- **CTA:** Updated `script.txt`, `voice_direction_sheet.md`, `subtitles.vtt`, and `build_v3.py` final card to `"Comment the word 'OS', and I'll DM you the link."`
- **Export:** Regenerated `narration.mp3` + `MAC-001.mp4` (734KB, 1080x1920) with 5-SFX mix; temp frames/WAVs cleaned.
