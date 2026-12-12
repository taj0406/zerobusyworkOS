# Social Setup Blueprint — ZeroBusyWorkOS

## Default Storefront & CTA Parameters
- **Default Storefront CTA:** `aadiworks2.gumroad.com/l/baedu`
- **Multi-Storefront Parameterization:**
  - `{{CTA_STOREFRONT_URL}}`: Target storefront URL (defaults to `aadiworks2.gumroad.com/l/baedu`)
  - `{{PRODUCT_NAME}}`: Product/offer name
  - `{{LEAD_MAGNET_KEYWORD}}`: Comment-to-DM trigger keyword

## Platform Lanes
1. **Instagram Reels / Carousels** (`jakeschincariol/instagram-agent-skill`)
   - Bio link: `{{CTA_STOREFRONT_URL}}`
   - Hook -> Value/Diagram -> Soft CTA ("Comment {{LEAD_MAGNET_KEYWORD}} or grab it at {{CTA_STOREFRONT_URL}}")
2. **Short-Form Vertical Video (9:16)** (`mac-page1/renders/`)
   - Voiceover: Voice Studio
   - Diagrams/Motion: `omkamal/animated-diagrams-skill`, `anidoodle` (non-character diagrams/icons only—zero animated characters, zero human faces), `tugrawork-creator/saas-motion-kit`, `HyperFrames`, `motionmaxxing`
   - Assembly: `MoneyPrinterTurbo` + `FFmpeg` (`ffmpeg` / `ffprobe`)
3. **LLM Routing**
   - All supported LLM calls route through `http://127.0.0.1:3001/v1` using `model: "auto"`.
