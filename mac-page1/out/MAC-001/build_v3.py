import os, math, wave, struct, subprocess

OUT_DIR = "/Users/aadijain/Desktop/AZA/Project X/Brands/zeroOS/mac-page1/out/MAC-001"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# 1. Multi-layered SFX (44.1kHz mono)
def write_wav(path, samples, sr=44100):
    with wave.open(path, "w") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        data = b"".join(struct.pack("<h", max(-32767, min(32767, int(s * 32767)))) for s in samples)
        w.writeframes(data)

sr = 44100
write_wav(os.path.join(OUT_DIR, "pop.wav"), [0.25 * math.exp(-t * 45) * math.sin(2 * math.pi * (420 + 280 * t) * t) for t in [i / sr for i in range(int(0.06 * sr))]])
write_wav(os.path.join(OUT_DIR, "tick.wav"), [0.20 * math.exp(-t * 70) * math.sin(2 * math.pi * 1100 * t) for t in [i / sr for i in range(int(0.04 * sr))]])
write_wav(os.path.join(OUT_DIR, "settle.wav"), [0.18 * math.exp(-t * 28) * math.sin(2 * math.pi * 240 * t) for t in [i / sr for i in range(int(0.09 * sr))]])
write_wav(os.path.join(OUT_DIR, "whoosh.wav"), [0.12 * math.sin(math.pi * t / 0.18) * math.sin(2 * math.pi * (180 + 400 * t) * t) for t in [i / sr for i in range(int(0.18 * sr))]])
write_wav(os.path.join(OUT_DIR, "chime.wav"), [0.22 * math.exp(-t * 8) * (math.sin(2 * math.pi * 587.33 * t) + 0.6 * math.sin(2 * math.pi * 880 * t)) for t in [i / sr for i in range(int(0.35 * sr))]])

# 2. 24 progressive 3-layer motion beats (duration, act, step, zoom, grid_y)
BEATS = [
    # Act 1 (0.0 - 4.5s)
    (1.2, "act1", 1, 1.000, 0),
    (1.1, "act1", 2, 1.012, 8),
    (1.1, "act1", 3, 1.025, 16),
    (1.1, "act1", 4, 1.038, 24),
    # Act 2 (4.5 - 15.0s)
    (2.0, "act2", 1, 1.000, 0),
    (2.0, "act2", 2, 1.010, 10),
    (2.0, "act2", 3, 1.020, 20),
    (2.2, "act2", 4, 1.030, 30),
    (2.3, "act2", 5, 1.042, 40),
    # Act 3 (15.0 - 20.5s)
    (1.8, "act3", 1, 1.000, 0),
    (1.8, "act3", 2, 1.018, 12),
    (1.9, "act3", 3, 1.035, 24),
    # Act 4 (20.5 - 30.0s)
    (1.8, "act4", 1, 1.000, 0),
    (1.9, "act4", 2, 1.012, 10),
    (1.9, "act4", 3, 1.024, 20),
    (1.9, "act4", 4, 1.036, 30),
    (2.0, "act4", 5, 1.045, 40),
    # Act 5 (30.0 - 41.064s)
    (2.5, "act5", 1, 1.000, 0),
    (2.5, "act5", 2, 1.015, 12),
    (3.0, "act5", 3, 1.030, 24),
    (3.064, "act5", 4, 1.042, 36),
]

def render_act_html(act, step, zoom, grid_y):
    s1 = "show" if step >= 1 else "hide"
    s2 = "show" if step >= 2 else "hide"
    s3 = "show" if step >= 3 else "hide"
    s4 = "show" if step >= 4 else "hide"
    s5 = "show" if step >= 5 else "hide"

    if act == "act1":
        kicker = "01 / THE REAL BOTTLENECK"
        h1 = f'<span class="{s1}">You don\'t have a <mark class="{s2}">lead</mark> problem.</span>'
        sub = f'<span class="{s2}">You have a <mark class="{s3}">memory</mark> problem.</span>'
        body = f"""
        <div class="card {s3}">
          <div class="row {s3}"><span class="dot red"></span><span>Unanswered DM</span><span class="tag">2d ago</span></div>
          <div class="row {s4}"><span class="dot amber"></span><span>Buried Email</span><span class="tag">4d ago</span></div>
          <div class="row {s4}"><span class="dot red"></span><span>Forgotten Sheet</span><span class="tag">Cold</span></div>
        </div>"""
    elif act == "act2":
        kicker = "02 / THE SCATTER TAX"
        h1 = f'<span class="{s1}">Inquiries land everywhere.</span>'
        sub = f'<span class="{s4}">Then client work hits — and leads go cold.</span>'
        body = f"""
        <div class="flow">
          <div class="node {s1}">DMs</div>
          <div class="arrow {s2}">→</div>
          <div class="node {s2}">Inbox</div>
          <div class="arrow {s3}">→</div>
          <div class="node {s3}">3 Sheets</div>
        </div>
        <div class="callout {s5}">Result: <mark class="{s5}">48h+ silent gap</mark></div>"""
    elif act == "act3":
        kicker = "03 / THE HIDDEN MATH"
        h1 = f'<span class="{s1}">2 lost clients / month</span>'
        sub = f'<span class="{s2}">Quietly costs you <mark class="{s3}">thousands</mark>.</span>'
        w = "18%" if step == 1 else ("52%" if step == 2 else "84%")
        body = f"""
        <div class="stat-box {s1}">
          <div class="stat-num">-2</div>
          <div class="stat-label">Clients / month</div>
          <div class="bar-wrap"><div class="bar-fill" style="width:{w}"></div></div>
        </div>"""
    elif act == "act4":
        kicker = "04 / ONE CLEAN SYSTEM"
        h1 = f'<span class="{s1}">Skip the 50-tab CRM.</span>'
        sub = f'<span class="{s2}">Catch every lead. Queue the next step.</span>'
        body = f"""
        <div class="os-card {s2}">
          <div class="os-head">Zero-Busywork OS — Leads</div>
          <div class="os-row {s3}"><span>✓ Auto-Capture</span><span class="pill">Active</span></div>
          <div class="os-row {s4}"><span>✓ Next-Step Trigger</span><span class="pill">Queued</span></div>
          <div class="os-row {s5}"><span>✓ Client Handoff</span><span class="pill">Ready</span></div>
        </div>"""
    else:
        kicker = "05 / ZERO-BUSYWORK BUSINESS OS"
        h1 = f'<span class="{s1}"><mark class="{s1}">$39, once.</mark></span>'
        sub = f'<span class="{s2}">No subscriptions. Zero setup headaches.</span>'
        body = f"""
        <div class="cta-card {s3}">
          <div class="cta-title">Comment the word <mark class="{s4}">"OS"</mark></div>
          <div class="cta-url {s4}">and I'll DM you the link.</div>
        </div>"""

    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    width: 1080px; height: 1920px; background: #FAF8F5; color: #111827;
    font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif;
    display: flex; flex-direction: column; justify-content: center;
    padding: 120px 88px;
    background-image: radial-gradient(#E5E0D8 1.5px, transparent 1.5px);
    background-size: 36px 36px;
    background-position: 0px {grid_y}px;
    transform: scale({zoom}); transform-origin: center center;
  }}
  .hide {{ opacity: 0; transform: translateY(16px); }}
  .show {{ opacity: 1; transform: translateY(0); }}
  .kicker {{ font-size: 26px; font-weight: 700; letter-spacing: 0.14em; color: #6B7280; margin-bottom: 36px; }}
  h1 {{ font-size: 82px; line-height: 1.08; font-weight: 800; letter-spacing: -0.03em; margin-bottom: 28px; }}
  .sub {{ font-size: 46px; line-height: 1.25; font-weight: 600; color: #374151; margin-bottom: 72px; }}
  mark {{ background: #FACC15; color: #111827; padding: 2px 14px; border-radius: 8px; }}
  mark.hide {{ background: transparent; }}
  .card, .os-card, .cta-card, .stat-box {{
    background: #FFFFFF; border: 3px solid #111827; border-radius: 24px; padding: 44px;
    box-shadow: 12px 12px 0px #111827;
  }}
  .row, .os-row {{
    display: flex; align-items: center; justify-content: space-between;
    font-size: 36px; font-weight: 600; padding: 24px 0; border-bottom: 2px solid #F3F4F6;
  }}
  .row:last-child, .os-row:last-child {{ border-bottom: none; }}
  .dot {{ width: 20px; height: 20px; border-radius: 50%; display: inline-block; margin-right: 16px; }}
  .red {{ background: #EF4444; }} .amber {{ background: #F59E0B; }}
  .tag, .pill {{ font-size: 26px; font-weight: 700; padding: 8px 20px; border-radius: 999px; background: #F3F4F6; color: #111827; }}
  .pill {{ background: #FEF08A; border: 2px solid #111827; }}
  .flow {{ display: flex; align-items: center; justify-content: space-between; gap: 16px; margin-bottom: 40px; }}
  .node {{
    flex: 1; text-align: center; background: #FFFFFF; border: 3px solid #111827;
    border-radius: 18px; padding: 36px 16px; font-size: 36px; font-weight: 800; box-shadow: 8px 8px 0px #111827;
  }}
  .arrow {{ font-size: 44px; font-weight: 800; }}
  .callout {{ font-size: 40px; font-weight: 700; text-align: center; margin-top: 16px; }}
  .stat-num {{ font-size: 120px; font-weight: 900; color: #111827; line-height: 1; }}
  .stat-label {{ font-size: 36px; font-weight: 600; color: #4B5563; margin: 12px 0 32px; }}
  .bar-wrap {{ height: 28px; background: #F3F4F6; border-radius: 14px; overflow: hidden; border: 2px solid #111827; }}
  .bar-fill {{ height: 100%; background: #FACC15; }}
  .os-head {{ font-size: 30px; font-weight: 800; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 20px; color: #6B7280; }}
  .cta-title {{ font-size: 52px; font-weight: 800; margin-bottom: 18px; }}
  .cta-url {{ font-size: 38px; font-weight: 700; color: #4B5563; }}
</style></head><body>
  <div class="kicker">{kicker}</div>
  <h1>{h1}</h1>
  <div class="sub">{sub}</div>
  {body}
</body></html>"""

for idx, (dur, act, step, zoom, grid_y) in enumerate(BEATS):
    html_path = os.path.join(OUT_DIR, f"v3_{idx:02d}.html")
    png_path = os.path.join(OUT_DIR, f"v3_{idx:02d}.png")
    with open(html_path, "w") as f:
        f.write(render_act_html(act, step, zoom, grid_y))
    subprocess.run([
        CHROME, "--headless", "--disable-gpu", "--hide-scrollbars",
        "--window-size=1080,1920", f"--screenshot={png_path}", f"file://{html_path}"
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print(f"Rendered {len(BEATS)} v3 frames + 5 SFX WAVs.")
