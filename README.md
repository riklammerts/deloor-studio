# De Loor Studio: nieuwe website (preview)

Statische website in HTML, CSS en vanilla JavaScript. Er zijn geen frameworks en geen buildstap op Netlify nodig.

- **Preview:** https://deloor-studio-preview.netlify.app (afgeschermd met `noindex`)
- **Huidige live site:** https://deloor.studio. Daaraan is niets veranderd.

## Merk en art direction: "Eén lijn"

- **Positionering:** De Loor Studio is een onafhankelijke creative & digital studio. Eén maker voor beeld, merk, web en groei.
- **Kernzin:** *Van eerste beeld tot laatste klik.* De werkrichting was "One creative partner, from brand to digital experience". Die is uitgewerkt tot een Nederlandse zin die beide uitersten van de studio benoemt: de camera en de klik.
- **Motief:** het hoekkader. Het is de zoeker van de camera én het selectiekader van een designtool. Het komt terug in de hero (film en web wisselen elkaar af in dezelfde zoeker), met tijdcode en REC/LIVE.
- **De lijn:** de vier disciplines staan op één doorlopende lijn, die meevult met het scrollen.
- **Typografie:**
  - Familjen Grotesk voor de koppen.
  - DM Sans voor de lopende tekst. Dat is hetzelfde lettertype als in de Instagram-carrousels.
  - Newsreader Italic voor accenten. Dit sluit aan op de cursieve koperkleurige kop van de oude site.
  - DM Mono voor metadata.
- **Kleur:**
  - Warm zwart `#0e0b09`, sluit aan op de oude `#0D0A07`.
  - Papier `#efe8df`.
  - Koper `#c8835a`, afgeleid van de "Costa Warm"-grade.

### Referenties

| Referentie | Wat ik eruit haalde |
|---|---|
| **Simon Holm Larsen** (simonholm.studio, Awwwards SOTD 2026) | Soloontwerper die zich niet groter voordoet: contactgegevens en lokale tijd in de header, projecten genummerd (01), grote projectnamen over beeld. |
| **Obys Agency** (obys.agency, Awwwards SOTD 2026) | Elk project gelabeld met branche én ingezette disciplines. Dat maakt het "geïntegreerde" zichtbaar. Hier gebruikt in de case-meta en de werkindex. |
| **Partizan** (partizan.com, Awwwards SOTD 2026) | Een filmisch, beeldgedreven werkoverzicht met korte creditregels per productie. Hier vertaald naar het asymmetrische werkraster op de homepage. |

Het zijn inspiratiebronnen, geen templates. Er is geen layout, code of beeld overgenomen.

## Structuur

```
/                 Home
/diensten/        4 disciplines + tarieven (#tarieven, #startshoot)
/werk/            Index van alle projecten, met filters
/werk/<case>/     Cases: le-sorelline, das-kaiserblick, qualithai, taartlab, stilte
/over/            Over de studio, werkwijze, gereedschap
/contact/         Contact; het formulier stelt een WhatsApp- of e-mailbericht op
/404.html
css/style.css     Alle stijlen
js/main.js        Alle interactie (geen afhankelijkheden)
tools/build.py    Genereert alle pagina's (header, footer en content op één plek)
```

## Aanpassen

1. Teksten, projecten en cases staan in `tools/build.py`. Projecten staan in de lijst `PROJECTS`, cases in `CASES`.
2. Bouw opnieuw met `python3 tools/build.py`.
3. Een nieuw project zet je in `PROJECTS`. Het komt dan vanzelf in de werkindex. Geef het een `slug` en een entry in `CASES` als het een eigen casepagina moet krijgen.
4. De status kan `done` (Afgerond), `live` (Lopend) of `dev` (In development) zijn.

## Publiceren

- **Preview:** het Netlify-project `deloor-studio-preview`. Uploaden kan met de Netlify CLI (`netlify deploy --prod`) of via de Netlify-koppeling.
- **Livegang op deloor.studio:** alleen na je akkoord. De huidige site draait via Cloud86/Plesk.

### Status livegang (18-12-2026)
- Beelden en video's staan nu in het project zelf (`assets/img/site`, `assets/video`). Ze zijn overgenomen uit de GitHub-repository `riklammerts/deloor-studio`. De film van Le Sorelline (41 MB) is vervangen door de korte loop.
- Voorwaarden en privacy zijn overgezet naar de nieuwe huisstijl (bron: `tools/legal/`).
- Noindex is uit `netlify.toml` gehaald.
- `CNAME` (www.deloor.studio) en `.nojekyll` staan klaar voor GitHub Pages.
- Nog te doen na livegang: analytics plaatsen en `sitemap.xml` indienen in Google Search Console.

### URL's

De oude site had één pagina met ankers. Die blijven werken:

- `/#werk` en `/#contact` bestaan nog op de homepage.
- `/#startshoot` en `/#tarieven` sturen door naar `/diensten/`.
- `/tarieven` en `/startshoot` hebben een 301-redirect in `netlify.toml`.

## Eerlijkheid in de content

- Er zijn geen klanten, resultaten, awards of teamleden verzonnen.
- De citaten komen van menukaart.deloor.studio.
- Status per project: Afgerond, Lopend of In development.
- **Bevestigd door Rik (18-12):** e-mail en loyalty horen bij Le Sorelline en nu ook bij Taartlab; vestigingsplaats Oosterhout; opleiding Communication and Multimedia Design.
- **Nog open:** jaartallen van Le Jadis, Stella Suites, Dopharma en Schoonheid in Stijl (nu weggelaten) en het portret op de Over-pagina (volgt).
