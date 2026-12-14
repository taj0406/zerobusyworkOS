import os, subprocess

OUT_DIR = "/Users/aadijain/Desktop/AZA/Project X/Brands/zeroOS/mac-page1/out/MAC-001"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

ACTS = [
    {
        "id": "act1",
        "kicker": "01 / THE REAL BOTTLENECK",
        "headline": "You don't have a <mark>lead</mark> problem.",
        "sub": "You have a <mark>memory</mark> problem.",
        "diagram": """
        <div class="card">
          <div class="row"><span class="dot red"></span><span>Unanswered DM</span><span class="tag">2d ago</span></div>
          <div class="row"><span class="dot amber"></span><span>Buried Email</span><span class="tag">4d ago</span></div>
          <div class="row"><span class="dot red"></span><span>Forgotten Sheet</span><span class="tag">Cold</span></div>
        </div>
        """
    },
    {
        "id": "act2",
        "kicker": "02 / THE SCATTER TAX",
        "headline": "Inquiries land everywhere.",
        "sub": "Then client work hits — and leads go cold.",
        "diagram": """
        <div class="flow">
          <div class="node">DMs</div>
          <div class="arrow">→</div>
          <div class="node">Inbox</div>
          <div class="arrow">→</div>
          <div class="node">3 Sheets</div>
        </div>
        <div class="callout">Result: <mark>48h+ silent gap</mark></div>
        """
    },
    {
        "id": "act3",
        "kicker": "03 / THE HIDDEN MATH",
        "headline": "2 lost clients / month",
        "sub": "Costs you <mark>thousands</mark> in quiet revenue.",
        "diagram": """
        <div class="stat-box">
          <div class="stat-num">-2</div>
          <div class="stat-label">Clients / month</div>
          <div class="bar-wrap"><div class="bar-fill"></div></div>
        </div>
        """
    },
    {
        "id": "act4",
        "kicker": "04 / ONE CLEAN SYSTEM",
        "headline": "Skip the 50-tab CRM.",
        "sub": "Capture every lead. Trigger the next step.",
        "diagram": """
        <div class="os-card">
          <div class="os-head">Zero-Busywork OS — Leads</div>
          <div class="os-row"><span>✓ Auto-Capture</span><span class="pill">Active</span></div>
          <div class="os-row"><span>✓ Next-Step Trigger</span><span class="pill">Queued</span></div>
          <div class="os-row"><span>✓ Client Handoff</span><span class="pill">Ready</span></div>
        </div>
        """
    },
    {
        "id": "act5",
        "kicker": "05 / ZERO-BUSYWORK BUSINESS OS",
        "headline": "<mark>$39, once.</mark>",
        "sub": "No subscriptions. Link in bio.",
        "diagram": """
        <div class="cta-card">
          <div class="cta-title">Zero-Busywork Business OS</div>
          <div class="cta-url">aadiworks2.gumroad.com/l/baedu</div>
        </div>
        """
    }
]

HTML_TMPL = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    width: 1080px; height: 1920px;
    background: #FAF8F5;
    color: #111827;
    font-family: -apple-system, BlinkMacSystemFont, "Inter", "Helvetica Neue", sans-serif;
    display: flex; flex-direction: column; justify-content: center;
    padding: 120px 88px;
    background-image: radial-gradient(#E5E0D8 1.5px, transparent 1.5px);
    background-size: 36px 36px;
  }}
  .kicker {{
    font-size: 26px; font-weight: 700; letter-spacing: 0.14em;
    color: #6B7280; margin-bottom: 36px;
  }}
  h1 {{
    font-size: 84px; line-height: 1.08; font-weight: 800;
    letter-spacing: -0.03em; margin-bottom: 28px;
  }}
  .sub {{
    font-size: 48px; line-height: 1.25; font-weight: 600;
    color: #374151; margin-bottom: 72px;
  }}
  mark {{
    background: #FACC15; color: #111827;
    padding: 2px 14px; border-radius: 8px;
  }}
  .card, .os-card, .cta-card, .stat-box {{
    background: #FFFFFF; border: 3px solid #111827;
    border-radius: 24px; padding: 44px;
    box-shadow: 12px 12px 0px #111827;
  }}
  .row, .os-row {{
    display: flex; align-items: center; justify-content: space-between;
    font-size: 36px; font-weight: 600; padding: 24px 0;
    border-bottom: 2px solid #F3F4F6;
  }}
  .row:last-child, .os-row:last-child {{ border-bottom: none; }}
  .dot {{ width: 20px; height: 20px; border-radius: 50%; display: inline-block; margin-right: 16px; }}
  .red {{ background: #EF4444; }} .amber {{ background: #F59E0B; }}
  .tag, .pill {{
    font-size: 26px; font-weight: 700; padding: 8px 20px;
    border-radius: 999px; background: #F3F4F6; color: #111827;
  }}
  .pill {{ background: #FEF08A; border: 2px solid #111827; }}
  .flow {{ display: flex; align-items: center; justify-content: space-between; gap: 16px; margin-bottom: 40px; }}
  .node {{
    flex: 1; text-align: center; background: #FFFFFF; border: 3px solid #111827;
    border-radius: 18px; padding: 36px 16px; font-size: 36px; font-weight: 800;
    box-shadow: 8px 8px 0px #111827;
  }}
  .arrow {{ font-size: 44px; font-weight: 800; }}
  .callout {{ font-size: 40px; font-weight: 700; text-align: center; margin-top: 16px; }}
  .stat-num {{ font-size: 120px; font-weight: 900; color: #111827; line-height: 1; }}
  .stat-label {{ font-size: 36px; font-weight: 600; color: #4B5563; margin: 12px 0 32px; }}
  .bar-wrap {{ height: 28px; background: #F3F4F6; border-radius: 14px; overflow: hidden; border: 2px solid #111827; }}
  .bar-fill {{ width: 78%; height: 100%; background: #FACC15; }}
  .os-head {{ font-size: 30px; font-weight: 800; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 20px; color: #6B7280; }}
  .cta-title {{ font-size: 52px; font-weight: 800; margin-bottom: 16px; }}
  .cta-url {{ font-size: 34px; font-weight: 700; color: #4B5563; }}
</style>
</head>
<body>
  <div class="kicker">{kicker}</div>
  <h1>{headline}</h1>
  <div class="sub">{sub}</div>
  {diagram}
</body>
</html>
"""

for act in ACTS:
    html_path = os.path.join(OUT_DIR, f"{act['id']}.html")
    png_path = os.path.join(OUT_DIR, f"{act['id']}.png")
    with open(html_path, "w") as f:
        f.write(HTML_TMPL.format(**act))
    subprocess.run([
        CHROME, "--headless", "--disable-gpu", "--hide-scrollbars",
        "--window-size=1080,1920", f"--screenshot={png_path}",
        f"file://{html_path}"
    ], check=True)
    print("Rendered", png_path)
