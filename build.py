#!/usr/bin/env python3
"""Generate one static page per offer from offers.js.

Usage:  python3 build.py
Reads window.CEREVIA_OFFERS from offers.js and writes <slug>/index.html plus the root index.html.
"""
import html, json, os, re

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://nepalgunji.github.io/cerevia-drops/"
HANDLE = "Cerevia_"

def load_offers():
    src = open(os.path.join(ROOT, "offers.js"), encoding="utf-8").read()
    start = src.index("[", src.index("CEREVIA_OFFERS"))
    end = src.rindex("]")
    body = src[start:end + 1]
    body = re.sub(r"(?m)^\s*//.*$", "", body)            # strip full-line // comments
    body = re.sub(r"([{,]\s*)([A-Za-z_]\w*)\s*:", r'\1"\2":', body)  # quote keys
    body = re.sub(r",(\s*[\]}])", r"\1", body)            # trailing commas
    return json.loads(body)

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="referrer" content="no-referrer">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Cerevia">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{site}assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@{handle}">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{site}assets/og.png">
<meta name="theme-color" content="#0b0b10">
<link rel="icon" href="{base}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{base}assets/style.css">
</head>
<body data-slug="{slug}">
<div class="wrap">
  <header>
    <a class="brand" href="{base}"><span class="mark">C</span>Cerevia</a>
    <span class="pill">a Cerevia drop</span>
  </header>

  <main id="flow" class="hidden">
    <div class="hero">
      <h1 id="headline"></h1>
      <p class="lede" id="lede"></p>
    </div>

    <div class="card">
      <div class="bars"><div class="bar on" id="bar1"></div><div class="bar" id="bar2"></div><div class="bar" id="bar3"></div></div>

      <section id="step1">
        <div class="step-label">Step 1 of 3</div>
        <h2>drop a post link</h2>
        <p class="sub">copy the link of any post on X and paste it below.</p>
        <label for="postUrl">X post link</label>
        <input id="postUrl" type="url" inputmode="url" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="https://x.com/username/status/...">
        <p class="error" id="postError" role="alert"></p>
        <button class="btn" id="continueBtn" type="button">continue</button>
        <p class="hint">your link stays in your browser. nothing is saved or sent.</p>
      </section>

      <section id="step2" class="hidden">
        <div class="step-label">Step 2 of 3</div>
        <h2 id="followTitle">follow @{handle}</h2>
        <p class="sub">tap follow, then come back to this tab.</p>
        <div class="added">&#10003; post link added</div>
        <div class="stack">
          <a class="btn" id="followBtn" href="https://x.com/intent/follow?screen_name={handle}" target="_blank" rel="noopener">follow @{handle} on X</a>
          <button class="btn ghost hidden" id="unlockBtn" type="button">i followed, unlock</button>
        </div>
        <p class="hint" id="followHint">button unlocks after you open the follow page and come back here. if nothing opens, allow popups for this site and tap follow again.</p>
      </section>

      <section id="step3" class="hidden">
        <div class="step-label">Step 3 of 3</div>
        <h2>unlocked</h2>
        <p class="sub">official link unlocked.</p>
        <div class="resource">
          <h3 id="offerName"></h3>
          <p id="offerNote"></p>
          <a class="btn big" id="officialBtn" href="#" target="_blank" rel="noopener noreferrer">open official page</a>
          <p class="hint"><a id="officialUrl" href="#" target="_blank" rel="noopener noreferrer" style="color:#c9c4ff"></a></p>
        </div>
        <p class="hint">save this post. more drops on @{handle}.</p>
      </section>
    </div>

    <p class="disclaimer">Offer is run by <span id="company"></span>. Check eligibility before signing up. Cerevia is not affiliated with <span>{company}</span>.</p>
  </main>

  <main id="missing" class="hidden">
    <div class="hero"><h1>drop not found</h1><p class="lede">this Cerevia drop doesn't exist or has ended.</p></div>
    <a class="btn" href="{base}">see all drops</a>
  </main>

  <footer>@{handle} &middot; AI &bull; Tech &bull; Innovation</footer>
</div>
<script src="{base}offers.js"></script>
<script src="{base}assets/app.js"></script>
</body>
</html>
"""

INDEX = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Cerevia drops</title>
<meta name="description" content="Drops from @{handle} on X.">
<meta property="og:title" content="Cerevia drops">
<meta property="og:description" content="Drops from @{handle} on X.">
<meta property="og:image" content="{site}assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0b0b10">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<div class="wrap">
  <header><span class="brand"><span class="mark">C</span>Cerevia</span><span class="pill">a Cerevia drop</span></header>
  <div class="hero"><h1>Cerevia drops</h1><p class="lede">latest drops from @{handle}.</p></div>
  <ul class="list">
{items}
  </ul>
  <footer>@{handle} &middot; AI &bull; Tech &bull; Innovation</footer>
</div>
</body>
</html>
"""

def main():
    offers = load_offers()
    seen = set()
    items = []
    for o in offers:
        slug = o["slug"].strip().strip("/")
        if not re.fullmatch(r"[a-z0-9-]+", slug):
            raise SystemExit(f"bad slug: {slug!r} (use lowercase letters, numbers, dashes)")
        if slug in seen:
            raise SystemExit(f"duplicate slug: {slug}")
        seen.add(slug)
        if not str(o.get("officialUrl", "")).startswith("https://"):
            raise SystemExit(f"{slug}: officialUrl must start with https://")
        e = {k: html.escape(str(v), quote=True) for k, v in o.items()}
        title = f"unlock {e['title']} — a Cerevia drop"
        desc = f"unlock {e['title']} — a Cerevia drop from @{HANDLE}. Offer is run by {e['company']}. Check eligibility before signing up."
        page = PAGE.format(title=title, desc=desc, url=f"{SITE}{slug}/", site=SITE, handle=HANDLE,
                           slug=slug, base="../", company=e["company"])
        os.makedirs(os.path.join(ROOT, slug), exist_ok=True)
        with open(os.path.join(ROOT, slug, "index.html"), "w", encoding="utf-8") as f:
            f.write(page)
        items.append(f'    <li><a href="{slug}/">{e["title"]}<span>{e["company"]} &rarr;</span></a></li>')
        print("built", f"{slug}/index.html")
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(INDEX.format(handle=HANDLE, site=SITE, items="\n".join(items)))
    print("built index.html")

if __name__ == "__main__":
    main()
