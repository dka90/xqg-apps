# Builds the static pages of the XQG Apps site. Run: python3 build.py
# Edit the values in SITE and APPS below, then run again.
import html

SITE = {
    "brand": "XQG Apps",
    "legal_name": "[Legal business name]",      # e.g. registered business / proprietor name
    "address": "[Business address, City, State PIN, India]",
    "email": "dkagrawal1990@gmail.com",
    "domain": "apps.xqg.co.in",
    "updated": "November 19, 2026",
}

# status: "live" = public on Google Play, "testing" = in Google Play testing, "soon" = coming soon
PLAY = {"pebble-pour": "com.pebblepour.game", "block-nest": "com.dka.blocknest"}
APPS = [
    ("pebble-pour", "Pebble Pour", "Color sort puzzle", "Pour pebbles from jar to jar until every jar holds one color. Calm, offline, with hidden pebbles, ice jars and a new theme every 10 levels.", "live"),
    ("block-nest", "Block Nest", "Block puzzle", "Drag blocks onto the 8x8 board, clear rows and columns, and chain big combos.", "testing"),
    ("bolt-pop", "Bolt Pop", "Screw puzzle", "Unscrew colorful bolts, drop the plates and sort every bolt into its box.", "soon"),
    ("tile-trio", "Tile Trio", "Tile match", "Tap tiles, match three of a kind and clear the layered board.", "soon"),
    ("arrow-out", "Arrow Out", "Logic puzzle", "Tap arrows to slide them off the board. Find the right order and avoid bumps.", "soon"),
    ("hexa-heap", "Hexa Heap", "Hexa sort", "Drop hexagon stacks, merge matching colors and clear heaps of ten.", "soon"),
    ("park-out", "Park Out", "Sliding puzzle", "Slide the cars back and forth to free the taxi from a packed parking lot.", "soon"),
    ("grid-pics", "Grid Pics", "Picture logic", "Use number clues to fill the grid and reveal hidden pixel pictures.", "soon"),
    ("word-mela", "Word Mela", "Word search", "Find hidden words in English and Hindi across hundreds of themed puzzles.", "soon"),
    ("link-lines", "Link Lines", "Connect the dots", "Connect matching dots with lines and fill every square.", "soon"),
    ("merge-drop", "Merge Drop", "Number merge", "Drop number blocks, merge matching numbers and reach the target tile.", "soon"),
]

NAV = [("index.html", "Home"), ("apps.html", "Apps"), ("about.html", "About"), ("contact.html", "Contact"), ("privacy.html", "Privacy")]

MARK = ('<svg class="mark" viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="8" fill="var(--accent)"/>'
        '<rect x="7" y="7" width="8" height="8" rx="2" fill="#fff"/><rect x="17" y="7" width="8" height="8" rx="2" fill="#fff" opacity=".7"/>'
        '<rect x="7" y="17" width="8" height="8" rx="2" fill="#fff" opacity=".7"/><circle cx="21" cy="21" r="4" fill="#fff"/></svg>')


def page(fname, title, desc, body):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == fname else ""}>{t}</a>' for h, t in NAV)
    s = SITE
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="https://{s['domain']}/{'' if fname == 'index.html' else fname}">
<link rel="icon" type="image/png" sizes="32x32" href="icon-32.png">
<link rel="apple-touch-icon" href="icon-180.webp">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="top">
  <div class="wrap bar">
    <a class="brand" href="index.html">{MARK}<span>{s['brand']}</span></a>
    <nav class="nav">{nav}</nav>
  </div>
</header>
<main>
{body}
</main>
<footer class="foot">
  <div class="wrap foot-grid">
    <div>
      <a class="brand" href="index.html">{MARK}<span>{s['brand']}</span></a>
      <p class="muted">Simple, fair mobile puzzle games for Android.<br>{s['brand']} is the apps and games studio of <a href="https://xqg.co.in">XQG Group</a>.</p>
    </div>
    <div>
      <p class="muted small">{s['legal_name']}<br>{s['address']}<br><a href="mailto:{s['email']}">{s['email']}</a></p>
    </div>
    <div class="foot-links">
      {nav}
    </div>
  </div>
  <div class="wrap small muted copy">&copy; 2026 {s['legal_name']}. All rights reserved. Google Play is a trademark of Google LLC.</div>
</footer>
</body>
</html>
"""


def card(a):
    slug, name, kind, text, status = a
    if status == "live":
        badge = f'<a class="badge live" href="https://play.google.com/store/apps/details?id={PLAY[slug]}&amp;referrer=utm_source%3Dwebsite">Get it on Google Play</a>'
    elif status == "testing":
        badge = '<span class="badge live">Testing on Google Play</span>'
    else:
        badge = '<span class="badge">Coming soon</span>'
    return f"""<article class="app">
  <img src="app-{slug}.webp" width="72" height="72" alt="{name} icon" loading="lazy">
  <div>
    <h3>{name}</h3>
    <p class="kind">{kind}</p>
    <p>{text}</p>
    {badge}
  </div>
</article>"""


s = SITE
pages = {}

pages["index.html"] = page("index.html", f"{s['brand']} | Mobile puzzle games for Android",
    f"{s['brand']} makes simple, fair puzzle games for Android, including Pebble Pour and Block Nest.", f"""
<section class="hero">
  <div class="wrap">
    <p class="eyebrow">Independent app &amp; game studio</p>
    <h1>Calm, fair puzzle games you can play anywhere.</h1>
    <p class="lead">{s['brand']} designs and publishes casual puzzle games for Android. Every game is free to play, works offline, and is built so every level can be won.</p>
    <div class="cta"><a class="btn" href="apps.html">See our games</a><a class="btn ghost" href="contact.html">Contact us</a></div>
  </div>
</section>
<section class="wrap section">
  <h2>Featured games</h2>
  <div class="apps">{''.join(card(a) for a in APPS if a[4] in ('live', 'testing'))}</div>
  <p><a href="apps.html">All {len(APPS)} games &rarr;</a></p>
</section>
<section class="wrap section">
  <h2>How we build games</h2>
  <div class="cols">
    <div class="pt"><h3>Fair by design</h3><p>Levels are checked by a solver before you see them, and difficulty adapts so you are never stuck for long.</p></div>
    <div class="pt"><h3>Light and offline</h3><p>Small downloads, low battery use, and no internet needed to play.</p></div>
    <div class="pt"><h3>Respect for players</h3><p>No accounts and no personal data asked for. Ads can be removed with one optional purchase.</p></div>
  </div>
</section>""")

pages["apps.html"] = page("apps.html", f"Apps | {s['brand']}",
    f"All games by {s['brand']}: Pebble Pour, Block Nest, Bolt Pop, Tile Trio and more.", f"""
<section class="wrap section">
  <h1>Our games</h1>
  <p class="lead">All our games are free on Android with optional ads and a one-time "Remove ads" purchase. Games marked "Coming soon" are being tested and will be released on Google Play over the coming months.</p>
  <div class="apps">{''.join(card(a) for a in APPS)}</div>
</section>""")

pages["about.html"] = page("about.html", f"About | {s['brand']}",
    f"About {s['brand']}, an independent mobile game studio from India.", f"""
<section class="wrap section narrow">
  <h1>About us</h1>
  <p class="lead">{s['brand']} is a small, independent studio from India that makes casual puzzle games for Android phones and tablets.</p>
  <p>We started in 2026 with one idea: puzzle games should be relaxing and fair. That means clear rules, no impossible levels, no pressure to pay, and games that run well on every phone, including older and low-cost devices.</p>
  <p>Our first game, Pebble Pour, is out now on Google Play. Block Nest is in testing, and nine more games are on the way.</p>
  <h2>Company details</h2>
  <dl class="facts">
    <dt>Business name</dt><dd>{s['legal_name']}</dd>
    <dt>Brand</dt><dd>{s['brand']} (part of XQG Group)</dd>
    <dt>Address</dt><dd>{s['address']}</dd>
    <dt>Email</dt><dd><a href="mailto:{s['email']}">{s['email']}</a></dd>
    <dt>Website</dt><dd>https://{s['domain']}</dd>
  </dl>
</section>""")

pages["contact.html"] = page("contact.html", f"Contact | {s['brand']}",
    f"Contact {s['brand']} for support, feedback or business enquiries.", f"""
<section class="wrap section narrow">
  <h1>Contact us</h1>
  <p class="lead">We read every message and usually reply within two working days.</p>
  <div class="contact">
    <div class="pt"><h3>Email</h3><p><a href="mailto:{s['email']}">{s['email']}</a></p><p class="muted small">For game support, please mention the game name and your phone model.</p></div>
    <div class="pt"><h3>Postal address</h3><p>{s['legal_name']}<br>{s['address']}</p></div>
  </div>
  <h2>Common questions</h2>
  <h3>I bought "Remove ads" on another phone</h3>
  <p>Open the game on the new phone with the same Google account and tap "Restore purchase" in Settings.</p>
  <h3>How do I get a refund?</h3>
  <p>Purchases are handled by Google Play. You can request a refund from your Google Play order history.</p>
  <h3>How do I delete my data?</h3>
  <p>Our games do not create accounts and keep your progress only on your device. Uninstalling the game deletes it. See our <a href="privacy.html">Privacy Policy</a>.</p>
</section>""")

pages["privacy.html"] = page("privacy.html", f"Privacy Policy | {s['brand']}",
    f"Privacy Policy for all apps and games published by {s['brand']}.", f"""
<section class="wrap section narrow prose">
  <h1>Privacy Policy</h1>
  <p class="muted">Last updated: {s['updated']}</p>
  <p>This Privacy Policy explains how {s['legal_name']} ("{s['brand']}", "we", "us") handles information in all apps and games we publish on Google Play and other stores, including {', '.join(a[1] for a in APPS)} (together, the "Apps"), and on this website.</p>

  <h2>1. Summary</h2>
  <ul>
    <li>We do not ask for your name, email, phone number or any account. There are no sign-ups.</li>
    <li>Game progress and settings are stored only on your device.</li>
    <li>The free versions show ads from Google AdMob, which collects some device data as described below.</li>
    <li>Purchases are processed by Google Play. We never see your payment details.</li>
  </ul>

  <h2>2. Information stored on your device</h2>
  <p>The Apps save your level progress, coins, boosters, settings and whether you bought "Remove ads" in the App's local storage on your device. This information is not sent to us. It is deleted when you clear the App's data or uninstall it.</p>

  <h2>3. Advertising (Google AdMob)</h2>
  <p>The free versions of the Apps show banner, full-screen and optional rewarded video ads provided by Google AdMob, a service of Google LLC. To show, limit and measure ads and to prevent fraud, AdMob may automatically collect:</p>
  <ul>
    <li>your device's advertising ID (Android Advertising ID),</li>
    <li>IP address and approximate location derived from it,</li>
    <li>device and app information (model, operating system, language, app version),</li>
    <li>ad interactions (which ads were shown or tapped), and crash and performance diagnostics.</li>
  </ul>
  <p>This data is collected and processed by Google under its own policies: <a href="https://policies.google.com/privacy">Google Privacy Policy</a> and <a href="https://policies.google.com/technologies/partner-sites">How Google uses information from sites or apps that use its services</a>. Data is sent over an encrypted connection.</p>
  <p><strong>Your choices.</strong> Where required by law (for example in the European Economic Area, the UK and Switzerland, and in some US states), the Apps ask for your consent before personalized ads are shown, using Google's consent tool, and you can change your choice later from the App's settings. You can also reset or delete your advertising ID, or opt out of personalized ads, in your Android settings under Google &gt; Ads.</p>

  <h2>4. In-app purchases</h2>
  <p>The Apps offer an optional one-time "Remove ads" purchase and may offer other optional in-app items. All payments are processed by Google Play under the <a href="https://payments.google.com/payments/apis-secure/u/0/get_legal_document?ldo=0&amp;ldt=privacynotice">Google Payments Privacy Notice</a>. We receive only a confirmation that a purchase was made, so the App can unlock it. We do not receive your name, card or bank details. Refunds are handled through Google Play.</p>

  <h2>5. Permissions</h2>
  <p>The Apps use the internet permission to load ads and verify purchases, and may use vibration for game feedback. They do not access your contacts, camera, microphone, photos, files or precise location.</p>

  <h2>6. Sharing</h2>
  <p>We do not sell personal information and we do not share any information with third parties, other than the data collected directly by Google AdMob and Google Play as described above. When you use the "Share" button, your phone's share menu opens and you choose what to send and to whom.</p>

  <h2>7. Children</h2>
  <p>The Apps are intended for a general audience and are not directed at children under 13. We do not knowingly collect personal information from children. If you believe a child has provided personal information, contact us and we will help remove it.</p>

  <h2>8. Data retention and deletion</h2>
  <p>We hold no personal data on our own servers. To delete the game data stored on your device, uninstall the App or clear its data in Android settings. To delete data held by Google for advertising, reset your advertising ID or use Google's <a href="https://myaccount.google.com/data-and-privacy">Data &amp; privacy</a> controls.</p>

  <h2>9. This website</h2>
  <p>This website does not use cookies, analytics or contact forms. Our hosting provider (GitHub Pages) may log technical data such as IP addresses for security. Fonts are loaded from Google Fonts.</p>

  <h2>10. Changes to this policy</h2>
  <p>We may update this policy when our Apps change. The "Last updated" date at the top shows the latest version. Significant changes will also be noted in the App's store listing.</p>

  <h2>11. Contact</h2>
  <p>For any privacy question or request, contact:<br>{s['legal_name']}<br>{s['address']}<br>Email: <a href="mailto:{s['email']}">{s['email']}</a></p>
</section>""")

pages["404.html"] = page("404.html", f"Page not found | {s['brand']}", "Page not found.", """
<section class="wrap section narrow"><h1>Page not found</h1><p>The page you are looking for does not exist. <a href="index.html">Go to the home page</a>.</p></section>""")

for f, c in pages.items():
    open(f, "w").write(c)
print("built", ", ".join(pages))
