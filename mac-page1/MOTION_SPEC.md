# Mac Page 1 — Motion Spec (`gsap-skills` + `motion-design-skill`)

- **Theme:** Light/warm paper (`#FAF8F5` / `#FFFFFF`), `#FACC15` highlighter sweeps, `#111827` ink.
- **Constraints:** 0 animated characters, 0 human faces, strictly 1 sequential render at a time.
- **Duration Table (80–1200ms):**
  - Micro-ticks / highlighters: `80–220ms` (`power2.out`)
  - Card / row entrances: `280–480ms` (`power3.out`, stagger `0.06–0.12s`)
  - Act / camera transitions: `600–1200ms` (`power3.inOut`)
- **3-Layer Motion:**
  1. **Primary:** Headline, card, or diagram node entrance synced to VTT cue.
  2. **Secondary:** `#FACC15` highlighter sweep + badge/pill pop (`<0.15` after primary).
  3. **Ambient:** Subtle dot-grid / camera scale (`1.00 -> 1.04` over act duration).
