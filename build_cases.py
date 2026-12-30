"""Generate the 10 SEO-enriched Engineering Mystery Lab dossier pages + sitemap.xml."""
from pathlib import Path
from html import escape
import json

CASES_DIR = Path(__file__).resolve().parent / "cases"
SITE_ROOT = Path(__file__).resolve().parent
BASE_URL = "https://engmysterylab.github.io"

CASES = [
    (
        "golden-gate-whistle",
        "Episode 01 — Aerodynamics",
        "Why the Golden Gate Bridge Started Singing",
        "In June 2020, engineers replaced the Golden Gate Bridge's west sidewalk railing with ~12,000 thinner vertical slats designed to reduce wind drag in 100 mph gusts.",
        "Instead of staying quiet, steady winds starting around 22–27 mph shed alternating Karman vortices off every uniform slat edge, turning the span into a giant acoustic reed vibrating between 280 and 1,100 Hz—audible over 3 miles across San Francisco.",
        "Following RWDI wind-tunnel testing, the Golden Gate District approved installing U-shaped aluminum clips lined with elastomer rubber dampers on all ~12,000 slats (~$450,000 fabrication estimate), disrupting vortex shedding and cutting modeled noise by roughly 75%.",
        "Golden Gate Bridge Highway and Transportation District (goldengate.org), RWDI wind-tunnel reports",
        "https://youtube.com/shorts/jBwU372-uxw",
    ),
    (
        "akashi-kaikyo-earthquake",
        "Episode 02 — Tectonics",
        "The Earthquake That Stretched a Bridge by 1 Full Meter",
        "While Japan's Akashi Kaikyo Bridge towers (282.8 m tall) were already standing over the Akashi Strait, the magnitude 7.3 Great Hanshin (Kobe) earthquake struck on January 17, 1995.",
        "Tectonic seabed movement shifted the two main tower foundations apart mid-construction, stretching the planned central suspension span from 1,990 meters to 1,991 meters before the road deck was even hung.",
        "Rather than demolishing the towers, engineers recalculated the catenary cable geometry and custom-lengthened the steel stiffening truss deck panels so the completed span opened safely in April 1998.",
        "Honshu-Shikoku Bridge Expressway Company (jb-honshi.co.jp), Encyclopaedia Britannica",
        "https://youtube.com/shorts/7vGgzYeSyAs",
    ),
    (
        "kansai-sinking-airport",
        "Episode 03 — Geotechnical Engineering",
        "The Airport That Sunk 13 Meters Into the Ocean",
        "Opened in 1994 on an artificial island in Osaka Bay, Kansai International Airport sits over deep Holocene and Pleistocene marine clay layers.",
        "As the island's weight squeezed water from the clay, settlement exceeded initial predictions—sinking the island more than 13 meters over three decades and threatening differential settlement across the 1.7-km Terminal 1 spine.",
        "Engineers built Terminal 1 on roughly 900 adjustable columns equipped with sensors and hydraulic jacks so maintenance crews can periodically lift sinking column bases and insert calibrated steel shim plates underneath.",
        "Kansai Airports (kansai-airports.co.jp), Smithsonian Magazine",
        "https://youtube.com/shorts/v8DT_Hz7btA",
    ),
    (
        "hoover-dam-cooling",
        "Episode 04 — Thermodynamics",
        "Why Hoover Dam Still Has 582 Miles of Steel Pipes Inside",
        "Concrete releases exothermic heat as cement hydrates. Pouring Hoover Dam's 3.25 million cubic yards as one solid monolith would have trapped heat inside for roughly 125 years, causing uneven contraction and structural cracks.",
        "To prevent thermal fracture during the 1933–1935 construction, the U.S. Bureau of Reclamation could not wait decades for natural cooling before impounding Lake Mead.",
        "Engineers cast the dam as interlocking vertical columns laced with 582 miles of 1-inch steel cooling pipes carrying river water and refrigerated chilled water—cooling the concrete in months before sealing the contraction joints permanently with 300-psi cement grout.",
        "U.S. Bureau of Reclamation (usbr.gov)",
        "https://youtube.com/shorts/MubOlEDfJGA",
    ),
    (
        "london-fryscraper",
        "Episode 05 — Architectural Optics",
        "How This Curved Tower Melted Camber's Car",
        "In 2013, the 37-story office tower at 20 Fenchurch Street in London (nicknamed the Walkie-Talkie) featured a sweeping concave south-facing glass facade.",
        "Because the curved wall acted like a giant parabolic mirror during low afternoon sun angles, reflected solar rays converged onto a narrow strip of Eastcheap street—spiking temperatures to 70–90°C and warping a parked Jaguar XJ's body panels (£946 repair).",
        "Developers mounted permanent horizontal aluminum sunshade louvres (brise-soleil) across the upper south facade to break up specular reflection and scatter sunlight harmlessly.",
        "The Guardian, The Independent, City A.M.",
        "https://youtube.com/shorts/UNR_6y57d_k",
    ),
    (
        "pisa-under-excavation",
        "Episode 06 — Soil Mechanics",
        "Why Engineers Dug UNDER Pisa's High Side",
        "By 1990, the Leaning Tower of Pisa tilted 5.5 degrees south, pushing masonry stresses on its overloaded southern base near brittle collapse.",
        "Pushing or pulling the 800-year-old marble tower upright from above risked snapping the hollow masonry cylinder immediately.",
        "Between 1999 and 2001, geotechnical teams applied controlled under-excavation—drilling angled steel auger tubes beneath the HIGH north side and extracting ~70 metric tons of soft clay so the tower gently settled back ~45 cm to a safe ~3.97 degrees.",
        "Royal Academy of Engineering (ingenia.org.uk), geotechnical committee records",
        "https://youtube.com/shorts/0f4gksmA5sI",
    ),
    (
        "citicorp-quartering-wind",
        "Episode 07 — Structural Ethics",
        "The Secret Midnight Fix That Saved NYC's 59-Story Tower",
        "Completed in 1977 over a Manhattan church, Citicorp Center balanced on four massive stilts placed at the midpoint of each wall instead of the corners, tied together by V-shaped chevron braces.",
        "In June 1978, an engineering student's phone question prompted structural engineer William LeMessurier to re-check 45-degree quartering winds—revealing that swapping welded joints for bolted connections during construction doubled wind forces on critical diagonals toward failure.",
        "Ahead of Hurricane Ella in summer 1978, crews worked secretly every night behind drywall office partitions, welding 2-inch steel reinforcing plates over more than 200 bolted joints until the tower exceeded safety margins.",
        "National Society of Professional Engineers (nspe.org), NIST/NIH Engineering Ethics case study",
        "https://youtube.com/shorts/oIVYtzKzqCA",
    ),
    (
        "comet-oval-windows",
        "Episode 08 — Fracture Mechanics",
        "Why Your Airplane Window Isn't Square",
        "At 35,000 feet, pressurized jet cabins inflate like an aluminum cylinder with every climb-and-descent pressurization cycle.",
        "Following two catastrophic 1954 de Havilland Comet 1 mid-air breakups, Royal Aircraft Establishment pressure-tank fatigue tests showed sharp 90-degree square cutout corners concentrated hoop stress ~2.6×–3× higher than surrounding skin—initiating fatigue cracks.",
        "Modern airliners eliminated sharp corners in favor of rounded oval window cutouts and thickened frame reinforcement, allowing cabin hoop stress to flow smoothly around the glass.",
        "FAA Lessons Learned (faa.gov), Royal Aircraft Establishment Fatigue Tests",
        "https://youtube.com/shorts/oGPfNmlIpAU",
    ),
    (
        "tacoma-narrows-flutter",
        "Episode 09 — Aeroelasticity",
        "Why Physics Textbooks Got Tacoma Narrows Wrong",
        "Just 129 days after opening in 1940, Washington's Tacoma Narrows suspension bridge tore itself apart under a steady ~42 mph wind.",
        "Many textbooks simplified the failure as simple forced resonance like a wine glass. In reality, solid 8-foot steel plate girders along the deck edges blocked airflow and created self-exciting aeroelastic flutter—twisting the deck up to 45 degrees in a runaway energy feedback loop.",
        "Modern long-span suspension bridges replace solid plate girders with open wind trusses, aerodynamic box decks, and mandatory wind-tunnel flutter testing before construction.",
        "Washington State DOT (wsdot.wa.gov), American Physical Society (aps.org)",
        "https://youtube.com/shorts/MSZiRtTxbrU",
    ),
    (
        "falkirk-wheel-archimedes",
        "Episode 10 — Hydrostatics",
        "How 1.5 kWh Lifts 1,200 Tons of Boats and Water",
        "In Scotland, the Falkirk Wheel bridges a 24-meter elevation drop between the Forth & Clyde and Union Canals, replacing 11 slow lock gates with a single rotating boat lift.",
        "A 1,200-ton structure lifting steel caissons filled with heavy canal boats sounds power-hungry—yet it uses just 1.5 kilowatt-hours per half-turn (comparable to boiling eight kitchen kettles).",
        "By Archimedes' Principle, any floating boat displaces its exact own weight in water, keeping both upper and lower caissons equal in total mass at all times while an internal epicyclic gear train keeps every boat level.",
        "Scottish Canals (scottishcanals.co.uk)",
        "https://youtube.com/shorts/EVzmKIpiZlA",
    ),
]

TPL = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <meta name="theme-color" content="#eae8e0" />
  <meta name="robots" content="index, follow" />
  <title>{title_esc} — Engineering Mysteries with Camber</title>
  <meta name="description" content="{desc_esc}" />
  <link rel="canonical" href="{canonical}" />
  <link rel="icon" href="../favicon.svg" type="image/svg+xml" />
  <meta property="og:type" content="article" />
  <meta property="og:site_name" content="Engineering Mysteries with Camber" />
  <meta property="og:title" content="{title_esc}" />
  <meta property="og:description" content="{desc_esc}" />
  <meta property="og:url" content="{canonical}" />
  <meta property="og:image" content="https://engmysterylab.github.io/og-cover.png" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{title_esc}" />
  <meta name="twitter:description" content="{desc_esc}" />
  <meta name="twitter:image" content="https://engmysterylab.github.io/og-cover.png" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@500;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="../styles.css" />
  <script type="application/ld+json">{schema_json}</script>
</head>
<body>
  <main class="container case-page">
    <a class="back-link" href="../index.html">
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M19 12H5M12 19l-7-7 7-7"/></svg>
      Back to Engineering Mysteries with Camber
    </a>
    <article class="dossier">
      <div class="dossier-meta">{tag}</div>
      <h1>{title_esc}</h1>
      <p>{p1}</p>
      <h2>What went wrong</h2>
      <p>{p2}</p>
      <h2>The engineering fix</h2>
      <p>{p3}</p>
      <div class="dossier-sources">
        <strong>Primary sources:</strong> {sources}
      </div>
      <div class="dossier-actions">
        <a class="pill-btn pill-dark" href="{yt_url}" target="_blank" rel="noopener">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>
          Watch the animated Short
        </a>
        <a class="pill-btn pill-outline" href="../index.html#archive">Interactive lab &amp; archive</a>
      </div>
    </article>
    <nav class="case-pager" aria-label="Case dossier navigation">
      {prev_link}
      {next_link}
    </nav>
  </main>
  <footer class="container">
    <div class="site-footer" style="max-width: 74ch;">
      <span>Engineering Mysteries with Camber (@EngWithCamber)</span>
      <a href="../index.html">All case studies</a>
    </div>
  </footer>
</body>
</html>
"""


def main() -> None:
    CASES_DIR.mkdir(parents=True, exist_ok=True)
    sitemap_urls = [f"{BASE_URL}/"]

    for idx, (slug, tag, title, p1, p2, p3, sources, yt_url) in enumerate(CASES):
        canonical = f"{BASE_URL}/cases/{slug}.html"
        sitemap_urls.append(canonical)
        schema = {
            "@context": "https://schema.org",
            "@graph": [
                {
                    "@type": "TechArticle",
                    "headline": title,
                    "description": p1,
                    "url": canonical,
                    "author": {"@type": "Organization", "name": "Engineering Mysteries with Camber"},
                    "publisher": {"@type": "Organization", "name": "Engineering Mysteries with Camber"},
                },
                {
                    "@type": "BreadcrumbList",
                    "itemListElement": [
                        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{BASE_URL}/"},
                        {"@type": "ListItem", "position": 2, "name": title, "item": canonical},
                    ],
                },
            ],
        }
        prev_item = CASES[(idx - 1) % len(CASES)]
        next_item = CASES[(idx + 1) % len(CASES)]
        prev_link = f'<a class="btn-action btn-dossier" href="./{prev_item[0]}.html">Previous: {escape(prev_item[1])}</a>'
        next_link = f'<a class="btn-action btn-dossier" href="./{next_item[0]}.html">Next: {escape(next_item[1])}</a>'

        html_out = TPL.format(
            tag=escape(tag),
            title_esc=escape(title),
            desc_esc=escape(p1[:158]),
            canonical=canonical,
            schema_json=json.dumps(schema),
            p1=escape(p1),
            p2=escape(p2),
            p3=escape(p3),
            sources=escape(sources),
            yt_url=yt_url,
            prev_link=prev_link,
            next_link=next_link,
        )
        (CASES_DIR / f"{slug}.html").write_text(html_out, encoding="utf-8")

    urlset = "\n".join(f"  <url><loc>{u}</loc></url>" for u in sitemap_urls)
    sitemap_xml = f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urlset}\n</urlset>\n'
    (SITE_ROOT / "sitemap.xml").write_text(sitemap_xml, encoding="utf-8")

    print(f"Generated {len(CASES)} SEO case pages + sitemap.xml in {SITE_ROOT}")


if __name__ == "__main__":
    main()
