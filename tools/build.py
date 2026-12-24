#!/usr/bin/env python3
"""Bouwt de statische pagina's van deloor.studio.

Gebruik:  python3 tools/build.py   (vanuit de projectmap)

Header, footer en <head> staan hier één keer; de inhoud per pagina ook.
Wil je alleen een tekst aanpassen, dan kan dat ook direct in de HTML,
maar wijzigingen in de HTML worden bij een nieuwe build overschreven.
"""
from pathlib import Path
import html, json

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://deloor.studio"
import hashlib as _h
from pathlib import Path as _P
_R = _P(__file__).resolve().parent.parent
VER = _h.md5((_R/"css/style.css").read_bytes() + (_R/"js/main.js").read_bytes()).hexdigest()[:8]
IMG = "/assets/img/site/"      # bestaande beelden van de huidige site
VID = "/assets/video/"
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg>'
WA = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>'

NAV = [("Werk", "/werk/"), ("Diensten", "/diensten/"), ("Over", "/over/"), ("Contact", "/contact/")]

def e(s):
    return html.escape(s, quote=True)

def head(title, desc, path, extra_ld=None):
    ld = {
        "@context": "https://schema.org", "@type": "ProfessionalService",
        "name": "De Loor Studio", "url": SITE + "/",
        "description": "Onafhankelijke creative & digital studio: film en fotografie, merk, websites en klantbinding.",
        "email": "hello@deloor.studio", "telephone": "+31641730319",
        "address": {"@type": "PostalAddress", "addressLocality": "Oosterhout", "addressRegion": "Noord-Brabant", "addressCountry": "NL"},
        "areaServed": ["NL", "BE", "AT", "IT"],
        "founder": {"@type": "Person", "name": "Rik Lammerts"},
        "sameAs": ["https://www.instagram.com/deloor.studio/"],
    }
    lds = [ld] + ([extra_ld] if extra_ld else [])
    ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    return f'''<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{path}">
<meta name="theme-color" content="#0e0b09">
<meta property="og:type" content="website">
<meta property="og:site_name" content="De Loor Studio">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{IMG}kaiserblick-aerial.webp">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/icons/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://www.deloor.studio">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Mono:wght@400&family=DM+Sans:opsz,wght@9..40,400;9..40,500&family=Familjen+Grotesk:wght@500;600&family=Newsreader:ital,opsz,wght@1,6..72,400&display=swap">
<link rel="stylesheet" href="/css/style.css?v={VER}">
{ld_html}
<!-- Analytics: plaats hier het script van Plausible of GA4. Klikken op knoppen met data-ev worden automatisch doorgegeven (zie js/main.js). -->
</head>
'''

def header(active):
    links = "".join(f'<a href="{u}"{" aria-current=\"page\"" if active == u else ""}>{t}</a>' for t, u in NAV)
    dlinks = "".join(f'<a href="{u}">{t}<span>0{i+1}</span></a>' for i, (t, u) in enumerate([("Home", "/")] + NAV))
    return f'''<body>
<a class="skip" href="#main">Naar de inhoud</a>
<header class="hd">
  <div class="wrap">
    <a class="logo" href="/" aria-label="De Loor Studio, naar home">De Loor<span class="dot">.</span></a>
    <nav class="nav" aria-label="Hoofdmenu">{links}</nav>
    <span class="hd-meta mono mute">Oosterhout · <span data-clock>--:--</span></span>
    <a class="btn sm hd-cta" href="/contact/" data-ev="cta_header">Start een project</a>
    <button class="menu-btn" aria-expanded="false" aria-controls="drawer"><b>Menu</b><i></i></button>
  </div>
</header>
<div class="drawer" id="drawer">
  <nav aria-label="Mobiel menu">{dlinks}</nav>
  <div class="foot mono mute"><a href="mailto:hello@deloor.studio">hello@deloor.studio</a><a href="https://wa.me/31641730319">WhatsApp</a></div>
</div>
'''

FOOTER = f'''<footer class="ft">
  <div class="wrap">
    <div class="ft-grid">
      <div><h4 class="mono mute">De Loor Studio</h4><p>Onafhankelijke creative &amp; digital studio.<br>Van eerste beeld tot laatste klik.</p></div>
      <div><h4 class="mono mute">Studio</h4><a href="/werk/">Werk</a><a href="/diensten/">Diensten</a><a href="/diensten/#tarieven">Tarieven</a><a href="/over/">Over</a></div>
      <div><h4 class="mono mute">Contact</h4><a href="mailto:hello@deloor.studio">hello@deloor.studio</a><a href="https://wa.me/31641730319">+31 6 41 73 03 19</a><a href="https://www.instagram.com/deloor.studio/">Instagram</a></div>
      <div><h4 class="mono mute">Ook van de studio</h4><a href="https://menukaart.deloor.studio">Digitale menukaarten</a><a href="https://taartlab.nl">Taartlab</a></div>
    </div>
    <div class="ft-word" aria-hidden="true">De Loor<span class="dot">.</span></div>
    <div class="ft-base">
      <span>© <span data-year>2026</span> De Loor Studio · Oosterhout</span>
      <span>KvK 89193423 · btw NL004706414B16</span>
      <span><a href="/voorwaarden.html">Algemene voorwaarden</a> · <a href="/privacy.html">Privacy</a></span>
    </div>
  </div>
</footer>
<nav class="pill" aria-label="Snel contact">
  <a href="https://wa.me/31641730319" data-ev="pill_whatsapp">{WA}WhatsApp</a>
  <a class="main" href="/contact/" data-ev="pill_contact">Start een project</a>
</nav>
<script src="/js/main.js?v={VER}" defer></script>
</body>
</html>
'''

def page(path, title, desc, active, body, ld=None):
    out = head(title, desc, path, ld) + header(active) + f'<main id="main">\n{body}\n</main>\n' + FOOTER
    target = ROOT / (path.strip("/") + "/index.html" if path != "/" else "index.html")
    if path.endswith(".html"):
        target = ROOT / path.strip("/")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(out, encoding="utf-8")
    print("✓", target.relative_to(ROOT))

def h(lines, cls="d1", tag="h1", extra=""):
    """Kop met maskerende regel-voor-regel reveal."""
    inner = "".join(f'<span class="ln"><span>{l}</span></span>' for l in lines)
    return f'<{tag} class="{cls} ln-wrap" {extra}>{inner}</{tag}>'

CTA = f'''<section class="cta">
  <div class="wrap">
    <p class="mono mute tag rv">Samenwerken</p>
    {h(["Vertel waar", 'je <span class="it cu">mee zit.</span>'], tag="h2")}
    <div class="cta-row rv">
      <div class="direct">
        <a href="mailto:hello@deloor.studio" data-ev="cta_mail">hello@deloor.studio</a>
        <a href="https://wa.me/31641730319" data-ev="cta_whatsapp">WhatsApp +31 6 41 73 03 19</a>
        <span class="mute">Je krijgt binnen 24 uur antwoord, van mij zelf.</span>
      </div>
      <a class="btn" href="/contact/" data-ev="cta_contact">Start een project {ARROW}</a>
    </div>
  </div>
</section>'''

# ---------------------------------------------------------------------------
# Projecten (één bron voor home, index en casepagina's)
# status: done | live (lopend) | dev (in ontwikkeling)
# ---------------------------------------------------------------------------
STATUS = {"done": "Afgerond", "live": "Lopend", "dev": "In development", "concept": "Concept"}
PROJECTS = [
    dict(slug="le-sorelline", name="Le Sorelline", sub="lunchroom", place="Eindhoven", year="2026", status="live",
         disc=["Film", "Fotografie", "Social content", "Menukaart", "Website", "E-mail", "Loyalty"], f="content web groei", img=IMG + "lesorelline-a2.jpg", case=True),
    dict(slug="das-kaiserblick", name="Das Kaiserblick", sub="hotel", place="Ellmau, Tirol", year="2026", status="done",
         disc=["Film", "Fotografie", "Drone"], f="content", img=IMG + "kaiserblick-terrace.webp", case=True),
    dict(slug="qualithai", name="QualiThai", sub="afhaal", place="Oosterhout", year="2026", status="done",
         disc=["Digitale menukaart", "Web"], f="web", img="/assets/img/work/qualithai-menu.webp", case=True),
    dict(slug="taartlab", name="Taartlab", sub="eigen merk", place="Eindhoven & Oosterhout", year="2026", status="live",
         disc=["Merk", "Website", "Bestelsysteem", "Stempelkaart", "E-mail", "Fotografie"], f="merk web groei content", img="/assets/img/work/taartlab-site-2.webp", case=True),
    dict(slug="stilte", name="Stilte", sub="app", place="Eigen product", year="2026", status="dev",
         disc=["Applicatie", "Product", "UX"], f="web", img="/assets/img/work/stilte-app.webp", case=True),
    dict(slug=None, name="Skyview Chalet", sub="chalet", place="Toblacher See, Zuid-Tirol", year="2026", status="done",
         disc=["Film", "Fotografie", "Drone"], f="content", img=IMG + "skyview-a22.jpg"),
    dict(slug=None, name="Ferienparadies Natterer See", sub="resort", place="Natters, Tirol", year="2026", status="done",
         disc=["Film", "Fotografie", "Drone"], f="content", img=IMG + "natterersee-lodges.webp"),
    dict(slug=None, name="Camping Olympia", sub="resort", place="Tirol", year="2026", status="done",
         disc=["Film", "Fotografie", "Drone"], f="content", img=IMG + "olympia-wellness.jpg"),
    dict(slug=None, name="Le Jadis", sub="hotelfilm", place="Mauritius", year="", status="done",
         disc=["Film"], f="content", img=""),
    dict(slug=None, name="Stella Suites", sub="boutique hotel", place="Goirle", year="", status="done",
         disc=["Fotografie", "Film"], f="content", img=""),
    dict(slug=None, name="Dopharma France", sub="bedrijfsproductie", place="Frankrijk", year="", status="done",
         disc=["Fotografie", "Video"], f="content", img=""),
    dict(slug="schoonheid-in-stijl", name="Schoonheid in Stijl", sub="salon", place="Oosterhout", year="2026", status="done",
         disc=["Website", "Prijslijst", "SEO", "Hosting"], f="web", img="/assets/img/work/schoonheid-site.webp", case=True),
    dict(slug=None, name="Fe-Male Value", sub="executive placement", place="Naarden", year="2026", status="concept",
         disc=["Website", "Art direction"], f="web merk dev", img="/assets/img/work/fe-male-value-concept.webp"),
    dict(slug=None, name="Menukaart-service", sub="eigen product", place="Horeca & salons", year="2026", status="live",
         disc=["Product", "Web", "Abonnement"], f="web groei", img="/assets/img/work/menukaart-service.webp", url="https://menukaart.deloor.studio"),
]

# ---------------------------------------------------------------------------
# HOME
# ---------------------------------------------------------------------------
def home():
    slides = f'''
      <div class="slide" data-mode="Film" data-cap="Das Kaiserblick · Tirol"><video src="{VID}kaiserblick-loop.mp4" muted playsinline loop preload="metadata" aria-hidden="true"></video></div>
      <div class="slide web" data-mode="Live" data-cap="Le Sorelline · menukaart NL/EN"><img src="/assets/img/work/lesorelline-menu.webp" alt="" loading="eager"></div>
      <div class="slide" data-mode="Film" data-cap="Le Sorelline · brand film"><video src="{VID}sorelline-loop.mp4" muted playsinline loop preload="none" aria-hidden="true"></video></div>
      <div class="slide web" data-mode="Live" data-cap="QualiThai · digitale menukaart"><img src="/assets/img/work/qualithai-menu.webp" alt="" loading="lazy"></div>
      <div class="slide" data-mode="Film" data-cap="Natterer See · Tirol"><video src="{VID}natterersee-loop.mp4" muted playsinline loop preload="none" aria-hidden="true"></video></div>
      <div class="slide web" data-mode="Live" data-cap="Schoonheid in Stijl · nieuwe website"><img src="/assets/img/work/schoonheid-site.webp" alt="" loading="lazy"></div>
      <div class="slide web" data-mode="Live" data-cap="Taartlab · eigen merk"><img src="/assets/img/work/taartlab-site-2.webp" alt="" loading="lazy"></div>'''

    def case_card(p, blurb, media):
        badge = f'<span class="badge{" dev" if p["status"]=="dev" else ""}">{STATUS[p["status"]]}</span>'
        disc = "".join(f"<span>{x}</span>" for x in p["disc"])
        return f'''<a class="case rv" href="/werk/{p["slug"]}/">
      <div class="case-media {media[0]}">{badge}{media[1]}</div>
      <div class="case-meta">
        <div class="top mono"><span>{p["place"]}</span><span>{p["year"]}</span></div>
        <h3 class="d3">{p["name"]} <span class="arrow">↗</span></h3>
        <div class="disc">{disc}</div>
        <p>{blurb}</p>
      </div>
    </a>'''
    P = {p["slug"]: p for p in PROJECTS if p.get("slug")}
    cases = "".join([
        case_card(P["le-sorelline"], "Film en foto voor Instagram, een tweetalige menukaart met eigen beeld, een ledenclub met geautomatiseerde e-mails, en nu een nieuwe website die de dag aan de bar volgt.",
                  ("", f'<img src="{IMG}lesorelline-a2.jpg" alt="Interieur van Le Sorelline: tafels aan het raam in de middagzon" loading="lazy" style="object-position:50% 62%">')),
        case_card(P["das-kaiserblick"], "Cinematografische film, interieurbeelden en drone voor een vijfsterren alpine resort in het Kaisergebirge.",
                  ("", f'<video src="{VID}kaiserblick-loop.mp4" muted playsinline loop autoplay preload="none" aria-label="Fragment uit de film voor Das Kaiserblick"></video>')),
        case_card(P["qualithai"], "Van één doorlopende lijst naar een kaart met categorieën, zoeken, labels voor pittigheid en de actuele openingstijden.",
                  ("web", '<img src="/assets/img/work/qualithai-menu.webp" alt="De digitale menukaart van QualiThai op een telefoon" loading="lazy">')),
        case_card(P["taartlab"], "Mijn eigen merk als proeftuin. Een website die de taart laat proeven, een eigen bestelsysteem, en een digitale stempelkaart die klanten laat terugkomen en doorsturen.",
                  ("web", '<img src="/assets/img/work/taartlab-site-2.webp" alt="De website van Taartlab op een telefoon" loading="lazy">')),
        case_card(P["schoonheid-in-stijl"], "Van een WordPress-site met 28 pagina's en plugins die steeds stukgingen naar één heldere site: alle behandelingen met duur en prijs, een afspraak via WhatsApp, en niets meer om bij te houden.",
                  ("web sis", '<img src="/assets/img/work/schoonheid-site.webp" alt="De nieuwe website van Schoonheid in Stijl op een telefoon" loading="lazy">')),
        case_card(P["stilte"], "Een app die mensen helpt overbelasting voor te zijn, en coaches hun werkboeken interactief laat maken. Nu in ontwikkeling.",
                  ("web stilte", '<img src="/assets/img/work/stilte-app.webp" alt="Startscherm van de Stilte-app in ontwikkeling: Goedenavond, en verder waar je gebleven was" loading="lazy">')),
    ])

    stops = [
        ("01", "Content &amp; Productie", "Beeld dat laat <span class='it'>voelen</span> hoe het is.", "Film, fotografie en reels die op locatie ontstaan, met je eigen ruimtes, gerechten en mensen. Geen stock, geen gegenereerde plaatjes.",
         ["Brandfilms", "Fotografie", "Social content", "Campagnes", "Drone"], "content"),
        ("02", "Merk &amp; Creatie", "Een merk dat overal <span class='it'>hetzelfde</span> klinkt.", "Van het eerste idee tot de huisstijl en de art direction van een shoot. Zodat je beeld, je site en je posts bij elkaar horen.",
         ["Concept", "Visuele identiteit", "Art direction", "Grafisch ontwerp"], "merk"),
        ("03", "Digital &amp; Web", "Websites die je beeld laten <span class='it'>werken</span>.", "Handgebouwde websites in HTML, CSS en JavaScript, digitale menukaarten en prijslijsten, en apps wanneer een website niet genoeg is.",
         ["Websites", "Webdesign", "Menukaarten", "Apps &amp; maatwerk"], "web"),
        ("04", "Groei &amp; Marketingtech", "Van eerste bezoek naar <span class='it'>vaste gast</span>.", "E-mail, loyalty en slimme automatisering die gasten laten terugkomen. De lijst met klanten is van jou, niet van een platform.",
         ["E-mailmarketing", "Loyalty", "Automatisering", "Klantbeleving"], "groei"),
    ]
    stops_html = "".join(f'''<div class="stop rv">
        <p class="mono">{n} — {t}</p>
        <h3 class="d3">{hd}</h3>
        <p>{p}</p>
        <ul>{"".join(f"<li>{x}</li>" for x in items)}</ul>
        <a class="link" href="/diensten/#{a}">Meer over {t.split(" &amp;")[0].lower()}</a>
      </div>''' for n, t, hd, p, items, a in stops)

    combos = [
        ("Merk <span class='op'>+</span> fotografie", "Een huisstijl met beeld dat er vanaf de eerste dag bij hoort, in plaats van stock dat later vervangen moet worden."),
        ("Website <span class='op'>+</span> content", "Een nieuwe site die bij livegang al gevuld is met je eigen foto's en film."),
        ("Loyalty <span class='op'>+</span> e-mail", "Een reden voor gasten om terug te komen, en een klantenlijst die van jou is."),
        ("Menukaart <span class='op'>+</span> seizoenscontent", "Je kaart op de telefoon van je gasten, elk seizoen met nieuw beeld van je gerechten."),
        ("Alles <span class='op'>=</span> <em>één lijn</em>", "Merk, beeld, site en klantbinding uit één hand. Eén aanspreekpunt, één stijl, geen overdrachten."),
    ]
    combos_html = "".join(f'<div class="combo rv"><div class="eq">{a}</div><p>{b}</p></div>' for a, b in combos)

    quotes = [
        ("Gasten zoeken nu zelf op hun telefoon wat ze willen. Aan de toonbank hoef ik veel minder uit te leggen.", "Dennis Schroders", "eigenaar, QualiThai · Oosterhout"),
        ("Buitenlandse gasten scannen de QR-code, tikken op EN en weten meteen wat ze bestellen. Dat scheelt ons elke dag uitleg aan de kassa.", "Laura Overwater", "eigenaresse, Le Sorelline · Eindhoven"),
        ("Eindelijk staan al mijn behandelingen overzichtelijk bij elkaar, met de duur en de prijs erbij.", "Anke Wiertz", "eigenaresse, Schoonheid in Stijl · Oosterhout"),
    ]
    quotes_html = "".join(f'<figure class="quote rv"><blockquote>“{q}”</blockquote><figcaption><b>{n}</b>{r}</figcaption></figure>' for q, n, r in quotes)

    ticker_words = ["Brandfilms", "Fotografie", "Reels", "Art direction", "Visuele identiteit", "Websites", "Digitale menukaarten", "Apps", "E-mailmarketing", "Loyalty", "Automatisering"]
    tick = "".join(f"<span>{w}</span>" for w in ticker_words * 2)

    body = f'''
<section class="hero" aria-label="Introductie">
  <div class="wrap">
    <div class="hero-top mono mute"><span class="tag">Creative &amp; digital studio</span><span>Oosterhout · NL / EU</span></div>
    {h(["Van eerste beeld", '<span class="row2">tot laatste <span class="it cu">klik.</span></span>'], cls="d1 hero-h")}
    <div class="hero-grid">
      <div class="hero-intro">
        <p><strong>De Loor Studio maakt het beeld, het merk, de website en het systeem dat klanten laat terugkomen.</strong> Ontworpen en gebouwd door één maker, dus alles in één lijn.</p>
        <div class="hero-ctas"><a class="btn" href="/contact/" data-ev="hero_contact">Start een project {ARROW}</a><a class="btn ghost" href="/werk/" data-ev="hero_work">Bekijk het werk</a></div>
      </div>
      <div class="finder frame rv" aria-label="Wisselende beelden uit film- en webprojecten">
        {slides}
        <span class="cross"></span>
        <div class="finder-ui">
          <div class="frow"><span class="rec"><i></i><span class="finder-mode">Film</span></span><span class="tc">00:00:00:00</span></div>
          <div class="frow"><span class="finder-cap">Das Kaiserblick · Tirol</span><span class="finder-n">01 / 06</span></div>
        </div>
      </div>
    </div>
  </div>
</section>

<div class="ticker" aria-hidden="true"><div class="ticker-track">{tick}</div></div>

<section class="sec light statement">
  <div class="wrap">
    <p class="mono mute tag rv">Wie, wat, waarom</p>
    {h(["Eén creatieve", 'partner. <span class="it">Van merk</span>', "tot ervaring."], cls="d2", tag="h2")}
    <div class="statement-body">
      <p class="lead rv">De meeste ondernemers hebben een fotograaf, een webbouwer, iemand voor de socials en een tool voor de nieuwsbrief. <strong>Vier partijen, vier stijlen, en niemand die het geheel bewaakt.</strong></p>
      <p class="lead rv">Bij De Loor Studio komt het samen. Ik film en fotografeer, ontwerp het merk, bouw de website zelf in code en zet de e-mail en loyalty op. Wat ik op locatie maak, gebruik ik direct in wat ik bouw.</p>
      <div class="facts rv">
        <div><b>30+</b><span>promofilms voor hospitality</span></div>
        <div><b>4</b><span>disciplines, één aanspreekpunt</span></div>
        <div><b>NL&nbsp;→&nbsp;Alpen</b><span>op locatie, waar het werk is</span></div>
        <div><b>100%</b><span>eigen beeld, geen stock</span></div>
      </div>
    </div>
  </div>
</section>

<section class="sec lijn">
  <div class="wrap">
    <div class="sec-head">
      <div><p class="mono mute tag rv">De lijn</p>{h(["Vier disciplines.", '<span class="it">Eén</span> doorlopende lijn.'], cls="d2", tag="h2")}</div>
      <p class="lead mute rv">Je kunt instappen waar het voor jou knelt. Een losse shoot, een nieuwe site of een klantenclub. Het sterkst wordt het als alles op elkaar aansluit.</p>
    </div>
    <div class="lijn-rail"><span class="fill"></span>{stops_html}</div>
  </div>
</section>

<section class="sec" id="werk">
  <div class="wrap">
    <div class="sec-head">
      <div><p class="mono mute tag rv">Geselecteerd werk</p>{h(["Waar beeld en", 'code <span class="it">samenkomen.</span>'], cls="d2", tag="h2")}</div>
      <p class="lead mute rv">Hotels in de Alpen, een lunchroom in Eindhoven, een afhaalrestaurant en een salon in Oosterhout, en een paar eigen projecten. Afgerond werk, lopend werk en wat nog in ontwikkeling is: eerlijk gemarkeerd.</p>
    </div>
    <div class="cases">{cases}</div>
    <p class="rv" style="margin-top:72px"><a class="btn ghost" href="/werk/">Alle projecten {ARROW}</a></p>
  </div>
</section>

<section class="sec light">
  <div class="wrap">
    <div class="sec-head">
      <div><p class="mono mute tag rv">Combinaties</p>{h(["Los kan.", 'Samen werkt <span class="it">beter.</span>'], cls="d2", tag="h2")}</div>
      <p class="lead rv" style="color:var(--mute-dark)">Een paar combinaties die vaak voor de hand liggen. Je hoeft niet alles te doen; je hoeft alleen niet alles los te regelen.</p>
    </div>
    <div class="combos">{combos_html}</div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <p class="mono mute tag rv" style="margin-bottom:40px">Opdrachtgevers over het werk</p>
    <div class="quotes">{quotes_html}</div>
  </div>
</section>

<section class="sec" style="padding-top:0">
  <div class="wrap about-t">
    <div><p class="mono mute tag rv">De maker</p>{h(["Geen bureau", 'met lagen. <span class="it">Eén maker.</span>'], cls="d2", tag="h2")}</div>
    <div class="cols rv">
      <figure class="portrait frame tight" style="max-width:300px;margin-bottom:12px"><img src="/assets/img/rik-portret-600.webp" alt="Portret van Rik Lammerts" loading="lazy"></figure>
      <p>Ik ben Rik Lammerts. Filmmaker en fotograaf, opgeleid in Communication and Multimedia Design, en inmiddels net zo vaak bezig met code als met een camera.</p>
      <p>Je praat met de persoon die op locatie staat, de site bouwt en de mails opzet. Dat houdt lijnen kort en het resultaat consistent.</p>
      <p><a class="link" href="/over/">Meer over de studio</a></p>
    </div>
  </div>
</section>
{CTA}'''
    page("/", "De Loor Studio · Creative & digital studio · Van eerste beeld tot laatste klik",
         "Onafhankelijke creative & digital studio uit Brabant. Film en fotografie, merk en art direction, websites en apps, e-mail en loyalty. Eén maker, één lijn.",
         "/", body)

# ---------------------------------------------------------------------------
# DIENSTEN
# ---------------------------------------------------------------------------
def diensten():
    blocks = [
        ("content", "01", "Content &amp; Productie", ["Beeld dat laat", '<span class="it">voelen</span> hoe het is.'],
         "Ik maak film en fotografie op locatie, bij jou. Je eigen kamers, gerechten, gasten en team, vastgelegd in een rustige, cinematografische stijl. Voor je site, Instagram, Google en campagnes.",
         [("Brandfilms en promofilms", "horizontaal &amp; 9:16"), ("Commerciële fotografie", "flits of warm naturel licht"), ("Socialmediacontent en reels", "per seizoen of per maand"), ("Campagneproducties", "concept tot oplevering"), ("Drone en luchtbeelden", "waar het mag en iets toevoegt")],
         'Bekijk: <a href="/werk/das-kaiserblick/">Das Kaiserblick</a> · <a href="/werk/le-sorelline/">Le Sorelline</a> · <a href="/werk/">alle films</a>'),
        ("merk", "02", "Merk &amp; Creatie", ["Een merk dat", 'overal <span class="it">hetzelfde</span> klinkt.'],
         "Voordat er beeld of code komt, staat het idee. Ik help met de positionering, de naam, de toon en de visuele identiteit, en ik regisseer de shoots zodat alles in dezelfde stijl blijft.",
         [("Creatieve conceptontwikkeling", "idee &amp; verhaal"), ("Visuele merkidentiteit", "logo, kleur, typografie"), ("Art direction", "voor shoots en campagnes"), ("Grafisch en digitaal design", "print, social, web"), ("Campagneontwikkeling", "van idee tot uitrol")],
         'Bekijk: <a href="/werk/taartlab/">Taartlab</a>, een eigen merk van naam tot mailinglijst'),
        ("web", "03", "Digital &amp; Web", ["Websites die je", 'beeld laten <span class="it">werken.</span>'],
         "Ik ontwerp en bouw websites zelf, in HTML, CSS en JavaScript. Snel, licht en zonder zware bouwpakketten. Voor horeca en salons maak ik digitale menukaarten en prijslijsten, en waar een website niet genoeg is, bouw ik een app.",
         [("Websites en high-end webdesign", "ontwerp + bouw"), ("HTML, CSS en JavaScript", "handgebouwd, snel"), ("Digitale menukaarten en prijslijsten", "eigen product"), ("Applicaties", "in opbouw: Stilte"), ("Hosting en onderhoud", "via Netlify")],
         'Bekijk: <a href="/werk/qualithai/">QualiThai</a> · <a href="https://menukaart.deloor.studio">menukaart.deloor.studio</a> · <a href="/werk/stilte/">Stilte</a>'),
        ("groei", "04", "Groei &amp; Marketingtech", ["Van eerste bezoek", 'naar <span class="it">vaste gast.</span>'],
         "Een mooie site levert pas echt op als mensen terugkomen. Ik zet e-mailmarketing op, bedenk loyalty die bij je zaak past en automatiseer wat steeds terugkomt. Met tools die je zelf kunt blijven gebruiken.",
         [("E-mailmarketing", "opzet, campagnes, flows"), ("Loyalty en klantbinding", "gastenclub, verwijzingen"), ("Marketingautomatisering", "minder handwerk"), ("Digitale klantbeleving", "QR, kaart, site, mail"), ("Marketingtechnologie", "koppelingen &amp; meten")],
         'Bekijk: <a href="/werk/le-sorelline/">Le Sorelline</a> · <a href="/werk/taartlab/">Taartlab</a>'),
    ]
    dnav = "".join(f'<a href="#{a}">{t}</a>' for a, _, t, *_ in blocks) + '<a href="#tarieven">Tarieven</a>'
    secs = ""
    for a, n, t, title, lead, offer, proof in blocks:
        lis = "".join(f"<li>{x}<span>{y}</span></li>" for x, y in offer)
        secs += f'''<section class="disc-block" id="{a}">
  <div class="wrap disc-grid">
    <div><span class="num">{n} — {t}</span>{h(title, cls="d2", tag="h2")}<p class="lead rv">{lead}</p><p class="proof rv">{proof}</p></div>
    <ul class="offer rv">{lis}</ul>
  </div>
</section>'''

    body = f'''
<section class="page-hero">
  <div class="wrap">
    <p class="mono tag rv">Diensten</p>
    {h(["Los te boeken.", '<span class="it">Sterker</span> samen.'])}
    <p class="lead rv">Vier disciplines onder één dak. Je kunt één ding laten doen, of het hele traject: van eerste idee en beeld tot website, e-mail en loyalty.</p>
  </div>
</section>
<nav class="dnav" aria-label="Disciplines"><div class="wrap">{dnav}</div></nav>
{secs}
<section class="sec light" id="tarieven">
  <div class="wrap">
    <span id="startshoot"></span>
    <div class="sec-head">
      <div><p class="mono mute tag rv">Tarieven · hospitality content</p>{h(["Begin klein.", 'Ga door <span class="it">als het past.</span>'], cls="d2", tag="h2")}</div>
      <p class="lead rv" style="color:var(--mute-dark)">Voor hotels, chalets en restaurants is er een vaste instap: de Startshoot. Een halve dag op locatie, zonder abonnement. Daarna kies je of je doorgaat met seizoenscontent.</p>
    </div>
    <div class="prices">
      <div class="price rv"><span class="mono">Begin hier</span><h3>Startshoot</h3><div class="amt">€495<small>eenmalig</small></div>
        <ul><li>Een halve dag op locatie</li><li>15 bewerkte foto's + 1 reel</li><li>Flits of warm naturel licht</li><li>Geleverd binnen 5 werkdagen</li><li>Past het niet? Gratis nieuwe shoot</li></ul></div>
      <div class="price rv"><span class="mono">Seizoenscontent</span><h3>Basis</h3><div class="amt">€350<small>/ maand</small></div>
        <ul><li>Eén shoot per kwartaal</li><li>20 stuks content per maand</li><li>Je post zelf, alles staat klaar</li><li>Maandrapport met je reserveringslink</li></ul></div>
      <div class="price feat rv"><span class="mono">Seizoenscontent</span><h3>Compleet</h3><div class="amt">€595<small>/ maand</small></div>
        <ul><li>Eén shoot per kwartaal</li><li>40 stuks content per maand</li><li>Ingepland op Instagram en Google</li><li>Teksten in NL, DE en EN, door jou goedgekeurd</li><li>Digitale menukaart inbegrepen</li></ul></div>
    </div>
    <div class="notes rv">
      <p><b>Startshoot verrekend.</b> Ga je door met seizoenscontent, dan verreken ik de €495 met je eerste kwartaal.</p>
      <p><b>Meerdere zaken?</b> Elke extra locatie in je groep: €395 per maand. Het eerste kwartaal staat vast, daarna per maand opzegbaar.</p>
      <p><b>Promofilm of losse productie:</b> vanaf €1.400. Een volledige dag film, foto en drone, ook in de Alpen. Reis en verblijf buiten Nederland in overleg.</p>
      <p>Reiskosten binnen Nederland zijn inbegrepen. Alle prijzen zijn exclusief btw.</p>
    </div>
    <div class="subprices">
      <div class="price rv"><span class="mono">Digital &amp; Web</span><h3>Digitale menukaart of prijslijst</h3><div class="amt">€349<small>eenmalig + €15 / maand</small></div>
        <ul><li>In je huisstijl, met categorieën en zoeken</li><li>Labels voor allergenen en pittigheid</li><li>QR-code en link voor je site en Google</li><li>Compleet-pakket: €499 + €25 per maand</li></ul>
        <p><a class="link" href="https://menukaart.deloor.studio">Alles over de menukaarten</a></p></div>
      <div class="price rv"><span class="mono">Merk · Web · Groei</span><h3>Websites, merk, e-mail en loyalty</h3><div class="amt" style="font-size:clamp(30px,3vw,40px)">Op maat</div>
        <ul><li>Eerst een kennismaking: wat wil je bereiken?</li><li>Daarna een voorstel met aanpak, planning en prijs</li><li>Los te boeken, of samen met content</li></ul>
        <p><a class="link" href="/contact/">Plan een kennismaking</a></p></div>
    </div>
  </div>
</section>
{CTA}'''
    page("/diensten/", "Diensten en tarieven · De Loor Studio",
         "Content & productie, merk & creatie, digital & web, en groei & marketingtechnologie. Los te boeken of als één traject. Inclusief tarieven voor hospitality content.",
         "/diensten/", body)

# ---------------------------------------------------------------------------
# WERK (index)
# ---------------------------------------------------------------------------
def werk():
    rows = ""
    for i, p in enumerate(PROJECTS, 1):
        href = f'/werk/{p["slug"]}/' if p.get("slug") else p.get("url")
        tag = "a" if href else "div"
        attrs = f'href="{href}"' if href else ""
        if href and href.startswith("http"): attrs += ' target="_blank" rel="noopener"'
        st = p["status"]
        rows += f'''<{tag} class="row{" has" if href else ""}" {attrs} data-f="{p["f"]} {st}" data-img="{p["img"]}">
      <span class="n">{i:02d}</span>
      <span class="t">{p["name"]}<small>{p["sub"]}</small></span>
      <span class="ds">{" · ".join(p["disc"])}</span>
      <span class="pl">{p["place"]}</span>
      <span class="st {st}">{STATUS[st]}{(" · " + p["year"]) if p["year"] and st == "done" else ""}</span>
    </{tag}>'''
    filters = [("all", "Alles"), ("content", "Content & productie"), ("merk", "Merk"), ("web", "Digital & web"), ("groei", "Groei"), ("dev", "In development")]
    fb = "".join(f'<button data-f="{a}" aria-pressed="{"true" if a=="all" else "false"}">{b}</button>' for a, b in filters)
    body = f'''
<section class="page-hero">
  <div class="wrap">
    <p class="mono tag rv">Werk · {len(PROJECTS)} projecten</p>
    {h(["Werk.", '<span class="it">Afgerond, lopend</span>', "en in de maak."])}
    <p class="lead rv">Film en foto voor hotels in de Alpen, websites en menukaarten voor ondernemers in Brabant, en eigen producten. Projecten met een pijl hebben een uitgebreide case.</p>
  </div>
</section>
<section style="padding-bottom:clamp(80px,10vw,140px)">
  <div class="wrap">
    <div class="filters rv" role="group" aria-label="Filter op discipline">{fb}</div>
    <div class="index">{rows}</div>
  </div>
  <div class="peek" aria-hidden="true"></div>
</section>
{CTA}'''
    page("/werk/", "Werk · De Loor Studio",
         "Projecten van De Loor Studio: hotelfilms in Tirol, websites en digitale menukaarten in Brabant, eigen merken en een app in ontwikkeling.",
         "/werk/", body)

# ---------------------------------------------------------------------------
# CASES
# ---------------------------------------------------------------------------
CASES = {
 "le-sorelline": dict(
   title=["Le Sorelline."], kicker="Italiaanse lunchroom · Eindhoven",
   meta=[("Opdrachtgever", "Le Sorelline"), ("Plaats", "Eindhoven"), ("Disciplines", "Film, foto, social, menukaart, website, e-mail, loyalty"), ("Jaar", "2026"), ("Status", "Lopend")],
   cover=("img", IMG + "lesorelline-a2.jpg", "Interieur van Le Sorelline: tafels aan het raam in de middagzon"),
   blocks=[
     ("De opdracht", "Een Italiaanse lunchroom en delicatessenzaak in het centrum van Eindhoven. Voor Le Sorelline maak ik het beeld: een brand film, interieur- en productfotografie en korte video's voor Instagram. Daarnaast de digitale kant: de menukaart, een knop op hun website en een ledenclub met e-mailmarketing."),
     ("De aanpak", "Omdat ik zowel het beeld maak als de digitale kant bouw, kon het één geheel worden. De foto's van de schiacciata en de dolci staan in de menukaart; dezelfde stijl loopt door in de reels."),
     ("Klantbinding", "In de menukaart staat een winactie: ‘Win een jaar lang gratis koffie’. Daaraan is een e-mailtool gekoppeld. Wie meedoet, komt via geautomatiseerde flows in de ledenclub van de lunchroom, en vaste e-mails zorgen dat leden terugkomen. Zo wordt een eenmalige bezoeker een vaste gast."),
     ("De nieuwe website", "Als laatste stap een nieuwe website: ‘Il banco’. De site volgt een dag aan de bar, van de eerste koffie tot de spritz, met mijn foto's groot in beeld. Bovenaan staat of de lunchroom nu open is, en de cadeaubon is met één tik te vinden. Het ontwerp is klaar; de site gaat binnenkort live."),
   ],
   done=[("Brand film en verticale video's voor Instagram", True), ("Interieur- en productfotografie", True), ("Digitale menukaart in het Nederlands en Engels, met eigen foto's en Mijn selectie", True), ("Zwevende knop op hun WordPress-site: ‘Reserveren vanaf 6 personen’", True), ("Winactie in de kaart: ‘Win een jaar lang gratis koffie’", True), ("E-mailtool gekoppeld aan de winactie", True), ("Ledenclub met geautomatiseerde flows: van deelnemer naar lid", True), ("Retentie-e-mails die leden laten terugkomen", True), ("Nieuwe website met live open/dicht-status en cadeaubon", "livegang volgt")],
   links=[("Bekijk de menukaart", "https://menu.lesorelline.nl/")],
   gallery=[(IMG + "lesorelline-a3.jpg", "Tafel en stoel bij het raam van Le Sorelline", "wide"), (IMG + "lesorelline-food.jpg", "Schiacciata bij Le Sorelline", ""), (IMG + "lesorelline-a5.jpg", "Medewerker van Le Sorelline met twee schiacciata", ""), ("/assets/img/work/lesorelline-site.webp", "Ontwerp van de nieuwe website van Le Sorelline op een telefoon", ""), ("/assets/img/work/lesorelline-menu.webp", "De menukaart op een telefoon", "")],
   quote=("Onze broodjes waren altijd al Italiaans, nu is onze kaart ook internationaal. Buitenlandse gasten scannen de QR-code, tikken op EN en weten meteen wat ze bestellen.", "Laura Overwater, eigenaresse"),
   nxt="das-kaiserblick"),
 "das-kaiserblick": dict(
   title=["Das", "Kaiserblick."], kicker="Vijfsterren alpine resort · Ellmau, Tirol",
   meta=[("Opdrachtgever", "Das Kaiserblick"), ("Plaats", "Ellmau, Oostenrijk"), ("Disciplines", "Film, fotografie, drone"), ("Jaar", "2026"), ("Uitrusting", "Sony ZV-E1 · DJI Mini 5 Pro")],
   cover=("video", VID + "kaiserblick-loop.mp4", "Fragment uit de film voor Das Kaiserblick"),
   blocks=[
     ("De opdracht", "Een vijfsterren alpine resort in het hart van het Tiroolse Kaisergebirge. Voor het resort maakte ik een cinematografische film, interieurbeelden en luchtbeelden met de drone."),
     ("Het beeld", "Rustig licht en een rustig tempo, met de bergen als decor. Het terras bij zonsondergang is een van de beelden die het resort het best samenvatten."),
   ],
   done=[("Cinematografische promofilm", True), ("Verticale film voor social media (9:16)", True), ("Interieur- en exterieurfotografie", True), ("Drone- en luchtbeelden", True)],
   links=[],
   gallery=[(IMG + "kaiserblick-terrace.webp", "Das Kaiserblick, terras bij zonsondergang", "wide"), (IMG + "kaiserblick-a27.jpg", "Das Kaiserblick", ""), (IMG + "kaiserblick-a25.jpg", "Das Kaiserblick", ""), (IMG + "kaiserblick-a20.jpg", "Das Kaiserblick", ""), (IMG + "kaiserblick-a7.jpg", "Das Kaiserblick", "")],
   quote=None, nxt="qualithai"),
 "qualithai": dict(
   title=["QualiThai."], kicker="Thais afhaalrestaurant · Oosterhout",
   meta=[("Opdrachtgever", "QualiThai"), ("Plaats", "Oosterhout"), ("Disciplines", "Digitale menukaart, web"), ("Jaar", "2026"), ("Status", "Live")],
   cover=("web", ["/assets/img/work/qualithai-menu.webp", "/assets/img/work/menukaart-service.webp"], "De menukaart van QualiThai"),
   blocks=[
     ("De vraag", "De kaart stond online als één doorlopende lijst. Op een telefoon is dat zoeken en schuiven, en aan de toonbank kwamen steeds dezelfde vragen terug: is het pittig, zitten er noten in, zijn jullie vandaag open?"),
     ("De oplossing", "Een digitale menukaart die werkt zoals gasten zoeken. Vaste categorieën bovenin, zoeken op gerecht of ingrediënt, filters, labels voor pittigheid en allergenen, en bovenaan of de zaak nu open is. Het menu is te openen vanaf hun eigen website."),
   ],
   done=[("32 gerechten en dranken in 8 categorieën met vaste navigatie", True), ("3 niveaus van pittigheid als label", True), ("Zoeken, ook op andere schrijfwijzen (pad thai / phad thai)", True), ("‘Mijn selectie’ met totaalprijs, zonder bestelsysteem of commissie", True), ("Open/gesloten met vaste sluitingsdagen", True)],
   links=[("Bekijk de menukaart", "https://qualithai-menu.netlify.app/"), ("Over de menukaart-service", "https://menukaart.deloor.studio")],
   gallery=[],
   quote=("Gasten zoeken nu zelf op hun telefoon wat ze willen. Aan de toonbank hoef ik veel minder uit te leggen. Ziet er goed uit, en alles is heel duidelijk.", "Dennis Schroders, eigenaar"),
   nxt="taartlab"),
 "taartlab": dict(
   title=["Taartlab."], kicker="Eigen merk · appeltaart voor in je vriezer",
   meta=[("Opdrachtgever", "Eigen project"), ("Plaats", "Eindhoven, Oosterhout, Breda"), ("Disciplines", "Merk, website, bestelsysteem, loyalty, foto"), ("Jaar", "2026"), ("Status", "Lopend")],
   cover=("web", ["/assets/img/work/taartlab-site-2.webp"], "De website van Taartlab op een telefoon"),
   blocks=[
     ("Waarom een eigen merk", "Taartlab is mijn proeftuin. Een klein merk waarmee ik alles zelf doorloop wat ik ook voor klanten doe: de naam en de toon, de website, de foto's, het bestellen en de klantbinding. Wat werkt, neem ik mee naar opdrachtgevers."),
     ("Een taart die je wilt proeven", "Taartlab verkoopt een appeltaart van patisseriekwaliteit, diepgevroren en voorgesneden. De site laat dat zien met eigen foto's in één warme kleurtoon en een taart in een doos die opengaat zodra je hem ziet. Je kiest een halve of hele taart en ziet meteen de punten verdeeld op de taart."),
     ("Kleine duwtjes, eerlijk gebracht", "De prijs staat per punt, naast wat een punt appeltaart in de lunchroom kost. De halve taart is een lage drempel om te proberen, de hele de voordeligste keuze. Een aftelklok loopt naar de echte besteldeadline, en wie die mist ziet wanneer de volgende levering is."),
     ("Klanten die terugkomen", "Achter de site draait een eigen systeem: bestellingen, een beheeromgeving met tweestapsverificatie en een digitale stempelkaart. Wie een vriend doorstuurt via WhatsApp, verdient een taartpunt. Reacties van het proefpanel komen alleen op de site met toestemming, met een eerlijk gemiddelde."),
   ],
   done=[("Naam, tone of voice en visuele stijl", True), ("Website met taartkiezer en prijs per punt", True), ("Productfotografie in één kleurtoon", True), ("Eigen bestelsysteem met betaalverzoek en beheer", True), ("Digitale stempelkaart en doorstuurbeloning", True), ("Proefpanel en Google-reviews", True), ("Pagina voor bestellingen op het werk", True), ("E-mailflows, structured data en sitemap", True)],
   links=[("Bekijk taartlab.nl", "https://taartlab.nl")],
   gallery=[], quote=None, nxt="schoonheid-in-stijl"),
 "schoonheid-in-stijl": dict(
   title=["Schoonheid", "in Stijl."], kicker="Huidverzorgingsspecialist · Oosterhout",
   meta=[("Opdrachtgever", "Schoonheid in Stijl"), ("Plaats", "Oosterhout"), ("Disciplines", "Website, prijslijst, SEO, hosting"), ("Jaar", "2026"), ("Status", "Live")],
   cover=("web", ["/assets/img/work/schoonheid-site.webp"], "De nieuwe website van Schoonheid in Stijl op een telefoon"),
   blocks=[
     ("De vraag", "Ik bouwde eerder de WordPress-site van Anke Wiertz. Elke update kon iets breken: plugins die ineens niet meer werkten, een contactformulier dat stopte. Dat kostte haar en mij steeds tijd en geld. En haar behandelingen en prijzen stonden verspreid over 28 losse pagina's."),
     ("De oplossing", "Een handgebouwde site zonder plugins of database, dus ook zonder updates die iets kunnen breken. De homepage laat de werkwijze in vier stappen zien, alle behandelingen met duur en prijs in drie tabbladen, en een afspraakformulier dat een WhatsApp-bericht klaarzet. Vijf behandelpagina's met veelgestelde vragen zorgen dat Google haar blijft vinden."),
     ("De verhuizing", "Alle oude adressen sturen door naar de juiste nieuwe pagina, zodat de plek in Google behouden blijft. Spam-adressen van de oude site geven netjes aan dat ze niet meer bestaan. Site en domein draaien nu op mijn eigen hosting, met een beveiligd certificaat."),
   ],
   done=[("Eén heldere site met vijf behandelpagina's in plaats van 28 pagina's", True), ("Alle behandelingen met duur en prijs in tabbladen", True), ("Afspraakformulier dat een WhatsApp-bericht opstelt", True), ("Open/gesloten-status en actiebalk op mobiel", True), ("Doorverwijzingen voor 21 oude adressen", True), ("Structured data, sitemap en veelgestelde vragen", True), ("Verhuizing van hosting en domein", True)],
   links=[("Bekijk schoonheidinstijl.nl", "https://www.schoonheidinstijl.nl")],
   gallery=[], quote=None, nxt="stilte"),
 "stilte": dict(
   title=["Stilte."], kicker="App in ontwikkeling",
   meta=[("Opdrachtgever", "Eigen product"), ("Platform", "Web-app"), ("Disciplines", "Product, UX, development"), ("Jaar", "2026"), ("Status", "In development")],
   cover=("web", ["/assets/img/work/stilte-app.webp"], "Startscherm van de Stilte-app in ontwikkeling"),
   blocks=[
     ("Het idee", "Een app die mensen helpt overbelasting en burn-out vóór te zijn. Tegelijk een hulpmiddel voor coaches, therapeuten en anderen die één op één of in kleine groepen werken, om hun werkboeken (vaak pdf's) digitaal en interactief te maken."),
     ("Waar het staat", "Stilte is in ontwikkeling. Er draait een eerste werkende versie als web-app: een rustig startscherm dat je terugbrengt naar waar je gebleven was, trajecten met niveaus, een tijdlijn, inzichten en een bibliotheek. Ook ‘vandaag niets’ is een keuze. Deze pagina groeit mee met de app."),
   ],
   done=[("Concept en doelgroepen", True), ("Eerste bouwversie, te testen als web-app", True), ("Interactieve werkboeken voor coaches", False), ("Testen met gebruikers", False)],
   links=[], gallery=[], quote=None, nxt="le-sorelline"),
}

def case_pages():
    P = {p["slug"]: p for p in PROJECTS if p.get("slug")}
    for slug, c in CASES.items():
        meta = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in c["meta"])
        kind, src, alt = c["cover"]
        if kind == "img": cover = f'<figure class="cs-cover rv"><img src="{src}" alt="{e(alt)}" fetchpriority="high"></figure>'
        elif kind == "video": cover = f'<figure class="cs-cover rv"><video src="{src}" muted playsinline loop autoplay preload="metadata" aria-label="{e(alt)}"></video></figure>'
        elif kind == "web": cover = f'<figure class="cs-cover web {slug} rv">' + "".join(f'<img src="{s}" alt="{e(alt)}">' for s in src) + '</figure>'
        else: cover = f'<figure class="cs-cover type rv" aria-hidden="true"><span>{src}</span></figure>'
        blocks = "".join(f'<div class="rv"><h2 class="d3">{t}</h2></div><div class="rv"><p>{p}</p></div>' for t, p in c["blocks"])
        done = "".join(f'<li class="{"" if ok is True else "open"}">{t}{"" if ok is True else " <span class=\"mono cu\">· " + (ok if isinstance(ok, str) else "in ontwikkeling") + "</span>"}</li>' for t, ok in c["done"])
        links = "".join(f'<a class="btn ghost" href="{u}" target="_blank" rel="noopener">{t} {ARROW}</a> ' for t, u in c["links"])
        gal = ""
        if c["gallery"]:
            gal = '<div class="full gallery rv">' + "".join(f'<figure class="{cls}"><img src="{s}" alt="{e(a)}" loading="lazy"></figure>' for s, a, cls in c["gallery"]) + '</div>'
        quote = ""
        if c["quote"]:
            quote = f'<section class="cs-quote"><div class="wrap"><figure class="rv"><blockquote>“{c["quote"][0]}”</blockquote><figcaption>{c["quote"][1]}</figcaption></figure></div></section>'
        nx = P[c["nxt"]]
        body = f'''
<section class="cs-hero">
  <div class="wrap">
    <p class="mono mute tag rv"><a href="/werk/" style="text-decoration:none">Werk</a> / {P[slug]["name"]}</p>
    <p class="mono mute rv" style="margin:18px 0 22px">{c["kicker"]}</p>
    {h(c["title"])}
    <dl class="cs-meta rv">{meta}</dl>
  </div>
</section>
<div class="wrap">{cover}</div>
<section>
  <div class="wrap cs-body">
    {blocks}
    <div class="rv"><h2 class="d3">Wat er is gemaakt</h2></div>
    <div class="rv"><ul class="done">{done}</ul><p style="margin-top:28px">{links}</p></div>
    {gal}
  </div>
</section>
{quote}
<a class="next" href="/werk/{nx["slug"]}/"><div class="wrap"><span class="mono">Volgende case</span><span class="d2">{nx["name"]} →</span></div></a>
{CTA}'''
        ld = {"@context": "https://schema.org", "@type": "CreativeWork", "name": P[slug]["name"], "creator": {"@type": "Organization", "name": "De Loor Studio"}, "url": f"{SITE}/werk/{slug}/"}
        page(f"/werk/{slug}/", f"{P[slug]['name']} · Werk · De Loor Studio", f"{P[slug]['name']}: {c['blocks'][0][1][:150]}", "/werk/", body, ld)

# ---------------------------------------------------------------------------
# OVER
# ---------------------------------------------------------------------------
def over():
    body = f'''
<section class="page-hero">
  <div class="wrap">
    <p class="mono tag rv">Over de studio</p>
    {h(["Eén maker.", '<span class="it">Van camera</span>', "tot code."])}
  </div>
</section>
<section class="sec" style="padding-top:0">
  <div class="wrap about-t" style="align-items:start">
    <figure class="portrait frame rv"><img src="/assets/img/rik-portret.webp" srcset="/assets/img/rik-portret-600.webp 600w, /assets/img/rik-portret.webp 1000w" sizes="(min-width: 900px) 45vw, 100vw" alt="Portret van Rik Lammerts, maker van De Loor Studio" loading="lazy"></figure>
    <div class="cols rv" style="font-size:18px">
      <p>Ik ben Rik Lammerts, de maker achter De Loor Studio. Ik studeerde Communication and Multimedia Design in Breda en werk vanuit Oosterhout. Als filmmaker en fotograaf werk ik voor hotels, chalets en restaurants, van Brabant tot diep in de Alpen.</p>
      <p>Goed beeld komt pas echt tot zijn recht als ook de plek klopt waar het terechtkomt: de website, de menukaart, de mail aan je gasten. Daarom bouw ik die ook. Websites in code, digitale menukaarten, e-mail en loyalty, en inmiddels een eigen app.</p>
      <p>De Loor Studio is daarom geen bureau met lagen en accountmanagers. Het is één studio waar beeld, merk, web en groei samenkomen. Je praat met de persoon die het werk maakt.</p>
    </div>
  </div>
</section>
<section class="sec light">
  <div class="wrap">
    <div class="sec-head"><div><p class="mono mute tag rv">Werkwijze</p>{h(["Zo werken we", '<span class="it">samen.</span>'], cls="d2", tag="h2")}</div>
    <p class="lead rv" style="color:var(--mute-dark)">Kleine stappen, snel iets zien, en pas doorgaan als het past.</p></div>
    <ol class="steps">
      <li class="rv"><div><h3>Kennismaken</h3><p>Een gesprek, op locatie of online. Wat wil je bereiken, wat is er al, en waar knelt het?</p></div></li>
      <li class="rv"><div><h3>Voorstel</h3><p>Een concreet plan: wat ik maak, in welke volgorde, wanneer en voor welke prijs.</p></div></li>
      <li class="rv"><div><h3>Maken</h3><p>Shoot, ontwerp en bouw. Tussendoor laat ik werk zien, zodat we samen bijsturen.</p></div></li>
      <li class="rv"><div><h3>Doorbouwen</h3><p>Na de oplevering houd ik het bij: nieuw beeld per seizoen, aanpassingen aan de site, campagnes in de mail.</p></div></li>
    </ol>
  </div>
</section>
<section class="sec">
  <div class="wrap about-t" style="align-items:start">
    <div><p class="mono mute tag rv">Gereedschap</p>{h(["Waar ik", '<span class="it">mee werk.</span>'], cls="d2", tag="h2")}</div>
    <div class="cols rv">
      <p class="mono">Beeld</p><div class="kit"><span>Sony ZV-E1</span><span>Sony G Master</span><span>DJI Mini 5 Pro</span><span>DaVinci Resolve</span><span>Lightroom Classic</span></div>
      <p class="mono" style="margin-top:18px">Web &amp; groei</p><div class="kit"><span>HTML</span><span>CSS</span><span>JavaScript</span><span>WordPress</span><span>Netlify</span><span>Brevo</span><span>Metricool</span></div>
    </div>
  </div>
</section>
{CTA}'''
    page("/over/", "Over De Loor Studio · Rik Lammerts",
         "De Loor Studio is de onafhankelijke studio van Rik Lammerts: filmmaker, fotograaf en webbouwer uit Brabant.",
         "/over/", body)

# ---------------------------------------------------------------------------
# CONTACT
# ---------------------------------------------------------------------------
def contact():
    topics = ["Film of fotografie", "Startshoot (hospitality)", "Merk of huisstijl", "Website", "Menukaart of prijslijst", "E-mail of loyalty", "Een app of maatwerk", "Weet ik nog niet"]
    chips = "".join(f'<label><input type="checkbox" name="onderwerp" value="{t}"><span>{t}</span></label>' for t in topics)
    body = f'''
<section class="page-hero">
  <div class="wrap">
    <p class="mono tag rv">Contact</p>
    {h(["Laten we", '<span class="it">iets maken.</span>'])}
    <p class="lead rv">Een vraag, een idee of een concreet project. Vertel kort waar je mee zit; je krijgt binnen 24 uur antwoord.</p>
  </div>
</section>
<section>
  <div class="wrap contact-grid">
    <div class="contact-direct rv">
      <div><p class="mono mute">E-mail</p><a class="big" href="mailto:hello@deloor.studio" data-ev="contact_mail_direct">hello@deloor.studio</a></div>
      <div><p class="mono mute">WhatsApp of bellen</p><a class="big" href="https://wa.me/31641730319" data-ev="contact_wa_direct">+31 6 41 73 03 19</a></div>
      <div><p class="mono mute">Instagram</p><a class="big" href="https://www.instagram.com/deloor.studio/">@deloor.studio</a></div>
      <p class="mute">Gevestigd in Oosterhout. Op locatie door heel Nederland; producties in de Alpen op aanvraag.</p>
    </div>
    <form class="form rv" id="contactform" novalidate>
      <fieldset class="chips"><legend>Waar gaat het over? (meerdere mag)</legend>{chips}</fieldset>
      <div class="field"><label for="naam">Je naam</label><input id="naam" name="naam" autocomplete="name" required></div>
      <div class="field"><label for="bedrijf">Bedrijf en plaats</label><input id="bedrijf" name="bedrijf" autocomplete="organization"></div>
      <div class="field"><label for="bericht">Je bericht</label><textarea id="bericht" name="bericht" placeholder="Wat wil je bereiken, en wanneer?" required></textarea></div>
      <div class="send"><button class="btn" type="submit">{WA} Verstuur via WhatsApp</button><a class="link" id="mailbtn" href="mailto:hello@deloor.studio">of stuur het per e-mail</a></div>
      <p class="mono mute" style="font-size:11px">Het formulier opent WhatsApp of je mailprogramma met je bericht klaar. Er wordt niets opgeslagen op deze site.</p>
    </form>
  </div>
</section>'''
    page("/contact/", "Contact · De Loor Studio", "Neem contact op met De Loor Studio: hello@deloor.studio of WhatsApp +31 6 41 73 03 19. Antwoord binnen 24 uur.", "/contact/", body)

def notfound():
    body = f'''<section class="nf"><div><p class="mono mute">404 · buiten beeld</p>{h(["Deze pagina", '<span class="it">bestaat niet.</span>'], cls="d2")}<p style="margin-top:32px"><a class="btn" href="/">Naar home {ARROW}</a></p></div></section>'''
    page("/404.html", "Pagina niet gevonden · De Loor Studio", "Deze pagina bestaat niet (meer).", "", body)

def legal():
    for slug, title in [("voorwaarden", "Algemene voorwaarden"), ("privacy", "Privacy")]:
        inner = (ROOT / "tools" / "legal" / f"{slug}.html").read_text(encoding="utf-8")
        body = f'<section class="page-hero" style="padding-bottom:0"><div class="wrap"><p class="mono tag">De Loor Studio</p></div></section><section><div class="wrap legal">{inner}</div></section>'
        page(f"/{slug}.html", f"{title} · De Loor Studio", f"{title} van De Loor Studio.", "", body)

if __name__ == "__main__":
    legal(); home(); diensten(); werk(); case_pages(); over(); contact(); notfound()
    urls = ["/", "/werk/", "/diensten/", "/over/", "/contact/"] + [f"/werk/{s}/" for s in CASES]
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    print("✓ sitemap.xml")
