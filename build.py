"""Génère edimbourg.html à partir de data.json.

Usage : python3 build.py   (vérifie d'abord les données avec check.py)
"""
import hashlib, html, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True  # pas de dossier __pycache__ dans le projet
from check import zones, TYPES  # lance la vérification : s'arrête avec un message clair si les données sont mauvaises

out = os.path.join(HERE, "edimbourg.html")
COLORS = {t: f"var({v})" for t, v in TYPES.items()}
ORDRE = list(TYPES)
e = lambda x: html.escape(str(x if x is not None else ""), quote=True)
fmt = lambda n: f"{n:,}".replace(",", " ") if n else ""

SPRITE = """<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<symbol id="i-plus" viewBox="0 0 16 16"><path d="M8 3v10M3 8h10" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></symbol>
<symbol id="i-out" viewBox="0 0 16 16"><path d="M6 3h7v7M13 3 4 12" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></symbol>
<symbol id="i-down" viewBox="0 0 16 16"><path d="M4 6l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></symbol>
<symbol id="i-up" viewBox="0 0 16 16"><path d="M8 13V3M3.5 7.5 8 3l4.5 4.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></symbol>
</defs></svg>"""
icon = lambda name, size=14: f'<svg width="{size}" height="{size}" aria-hidden="true"><use href="#i-{name}"/></svg>'
ICON_PLUS, ICON_OUT, ICON_UP, ICON_DOWN = icon("plus"), icon("out"), icon("up", 12), icon("down")

index = "\n".join(f'<a href="#z-{e(z["id"])}">{e(z["title"])}</a>' for z in zones)
types = "\n".join(f'<button type="button" data-t="{e(c)}" style="--c:{v}"><i></i>{e(c)}</button>' for c, v in COLORS.items())


def card(p):
    note_txt = p.get("p")
    closed = p["c"] == "Fermé"
    if p.get("r"):
        meta = f'<span class="stars">★ {p["r"]:.1f}</span>' + (f'<span>{fmt(p["v"])} avis Google</span>' if p.get("v") else "")
    else:
        meta = f'<span>{e(p["t"])}</span>' if p["t"] != p["c"] else ""
    note = f'<p class="note">« {e(note_txt)} »</p>' if note_txt else ""
    rating = (f'<div class="m-line"><b>Note</b><span><span class="stars">★ {p["r"]:.1f}</span>{" · " + fmt(p["v"]) + " avis" if p.get("v") else ""}</span></div>'
              if p.get("r") else "")
    cat = f'<div class="m-line"><b>Catégorie</b><span>{e(p["t"])}</span></div>' if p["t"] != p["c"] else ""
    return f'''<details class="card{' closed' if closed else ''}" data-c="{e(p["c"])}" style="--c:{COLORS.get(p["c"], "var(--hotel)")}">
<summary><span class="tag"><i></i>{e(p["c"])}</span><h3>{e(p["n"])}</h3>{note}<div class="meta">{meta}<span class="plus">{ICON_PLUS}</span></div></summary>
<div class="more">{rating}<div class="m-line"><b>Adresse</b><span>{e(p["a"])}</span></div>{cat}<a class="btn" href="{e(p["m"])}">Ouvrir dans Google Maps {ICON_OUT}</a></div>
</details>'''


sections = []
for z in zones:
    places = sorted(z["places"], key=lambda p: ORDRE.index(p["c"]))  # par type, dans l'ordre de TYPES (fermés en dernier)
    n = len(places)
    sections.append(f'''<section class="zone" id="z-{e(z["id"])}">
<h2>{e(z["title"])} <small>{n} lieu{"x" if n > 1 else ""}</small></h2>
<p class="lead">{e(z["lead"])}</p>
<div class="cards">
{chr(10).join(card(p) for p in places)}
</div>
<a class="top" href="#haut">{ICON_UP} Retour en haut</a>
</section>''')

page = f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#f6f2ea" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#14191c" media="(prefers-color-scheme: dark)">
<title>Liste Édimbourg</title>
<style>
:root{{
  color-scheme:light dark;
  --bg:#f6f2ea; --ink:#1f2a30; --muted:#5a6267; --card:#fffdf9; --line:#e6dfd2;
  --accent:#1d4e5f; --accent-soft:#e3eef1; --stars:#8a5f00; --note:#3b464c;
  --resto:#e8774a; --cafe:#e0a92e; --pub:#7b5ea7; --voir:#3d7fb8; --close:#3f8f6b;
  --libr:#c2485a; --shop:#d15f9a; --hotel:#5b6770; --ferme:#9aa0a4;
  --serif:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;
  --sans:-apple-system,system-ui,"Segoe UI",Roboto,sans-serif;
  --s1:4px; --s2:8px; --s3:12px; --s4:16px; --s6:24px; --s8:32px; --s10:40px;
  --bar-h:64px;
}}
@media (prefers-color-scheme:dark){{:root{{
  --bg:#14191c; --ink:#ece7de; --muted:#a3abaf; --card:#1c2327; --line:#2c3438;
  --accent-soft:#2a3a40; --stars:#e0b45a; --note:#c9c4bb;
}}}}
[hidden]{{display:none!important}}
*{{box-sizing:border-box;margin:0;padding:0}}
html{{scroll-behavior:smooth;-webkit-text-size-adjust:100%;scroll-padding-top:calc(var(--bar-h) + env(safe-area-inset-top,0px))}}
@media (prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}*{{transition:none!important}}}}
body{{font-family:var(--sans);background:var(--bg);color:var(--ink);line-height:1.45}}
::selection{{background:color-mix(in srgb,var(--accent) 30%,transparent)}}
:focus-visible{{outline:3px solid var(--voir);outline-offset:2px;border-radius:8px}}
.wrap{{max-width:1180px;margin:0 auto;padding-inline:max(var(--s4),env(safe-area-inset-left,0px))}}
header{{padding:calc(var(--s8) + env(safe-area-inset-top,0px)) 0 var(--s4)}}
h1{{font-family:var(--serif);font-weight:700;font-size:clamp(30px,7vw,44px);letter-spacing:-.01em;line-height:1.05}}
header p{{color:var(--muted);margin-top:var(--s1)}}
.index{{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));column-gap:var(--s6)}}
.index a{{display:flex;align-items:center;min-height:44px;padding:11px 0;border-bottom:1px solid var(--line);color:var(--ink);text-decoration:none;font-size:15px;font-weight:500;line-height:1.3;text-wrap:balance}}
.index a:active{{color:var(--accent)}}
.bar{{position:-webkit-sticky;position:sticky;top:0;z-index:5;margin-top:var(--s6);background:color-mix(in srgb,var(--bg) 94%,transparent);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);border-bottom:1px solid var(--line);padding:var(--s2) 0;padding-top:calc(var(--s2) + env(safe-area-inset-top,0px))}}
.bar-in{{display:flex;gap:var(--s2);position:relative}}
.pick{{min-width:0}}
.pick.quartier{{flex:1 1 auto;max-width:420px}}
.pick summary{{list-style:none;cursor:pointer;display:flex;align-items:center;gap:var(--s2);min-height:44px;padding:0 var(--s4);background:var(--card);border:1px solid var(--line);border-radius:999px;font-weight:600;font-size:15px}}
.pick summary::-webkit-details-marker{{display:none}}
.pick summary span{{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.pick summary svg{{flex:none;color:var(--muted);transition:transform .2s}}
.pick[open] summary{{background:var(--ink);color:var(--bg);border-color:var(--ink)}}
.pick[open] summary svg{{transform:rotate(180deg);color:inherit}}
.panel{{position:absolute;left:0;right:0;top:calc(100% + var(--s2));background:var(--bg);border:1px solid var(--line);border-radius:16px;padding:var(--s3);box-shadow:0 16px 40px rgba(20,25,28,.22);max-height:min(70vh,560px);overflow:auto;overscroll-behavior:contain}}
.pick.type{{display:none}}
.js .pick.type{{display:block}}
.js:not(.passe) .pick.quartier{{display:none}}
.types{{display:flex;flex-wrap:wrap;gap:var(--s2)}}
.types button{{display:inline-flex;align-items:center;gap:var(--s2);min-height:44px;padding:0 var(--s4);background:var(--card);border:1px solid var(--line);border-radius:999px;font:inherit;font-size:15px;font-weight:500;color:var(--ink);cursor:pointer}}
.types button:disabled{{opacity:.4;cursor:default}}
.types button i{{width:10px;height:10px;border-radius:50%;background:var(--c,var(--ink))}}
.types button.on{{background:var(--ink);color:var(--bg);border-color:var(--ink)}}
.zone{{padding-top:var(--s10)}}
.zone h2{{font-family:var(--serif);font-weight:700;font-size:26px;line-height:1.15;display:flex;align-items:baseline;gap:var(--s2) var(--s3);flex-wrap:wrap;text-wrap:balance}}
.zone h2 small{{font-family:var(--sans);font-size:13px;font-weight:500;color:var(--muted);background:var(--accent-soft);padding:2px 10px;border-radius:999px}}
.zone .lead{{color:var(--muted);margin:var(--s2) 0 var(--s4);max-width:60ch;text-wrap:pretty}}
.cards{{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:var(--s3)}}
.card{{background:var(--card);border:1px solid var(--line);border-radius:14px}}
.card.closed{{opacity:.6}}
.card.closed h3{{text-decoration:line-through;text-decoration-thickness:1px}}
.card summary{{list-style:none;cursor:pointer;padding:var(--s4);display:flex;flex-direction:column;gap:6px;border-radius:14px}}
.card:not([open]) summary{{box-sizing:border-box;height:100%}}
.card summary::-webkit-details-marker{{display:none}}
.card h3{{font-size:17px;font-weight:600;line-height:1.3}}
.tag{{display:inline-flex;align-items:center;gap:6px;align-self:flex-start;font-size:12px;font-weight:600;letter-spacing:.01em;color:var(--muted)}}
.tag i{{width:9px;height:9px;border-radius:50%;background:var(--c)}}
.note{{font-size:15px;color:var(--note);font-style:italic;text-wrap:pretty}}
.meta{{margin-top:auto;font-size:13px;color:var(--muted);display:flex;gap:var(--s3);align-items:center;min-height:28px;font-variant-numeric:tabular-nums}}
.plus{{margin-left:auto;width:28px;height:28px;flex:none;border-radius:50%;background:var(--accent-soft);color:var(--ink);display:grid;place-items:center;transition:transform .25s cubic-bezier(.2,.8,.2,1)}}
.card[open] .plus{{transform:rotate(45deg)}}
.stars{{color:var(--stars);font-weight:600}}
.more{{margin:0 var(--s4);padding:var(--s3) 0 var(--s4);display:flex;flex-direction:column;gap:var(--s2);border-top:1px solid var(--line)}}
.m-line{{display:flex;gap:var(--s3);font-size:15px}}
.m-line b{{min-width:80px;color:var(--muted);font-weight:500;font-size:13px;padding-top:2px}}
.btn{{margin-top:var(--s2);display:flex;justify-content:center;align-items:center;gap:var(--s2);background:var(--accent);color:#fff;text-decoration:none;font-weight:600;padding:12px;border-radius:12px;min-height:44px}}
.top{{display:inline-flex;align-items:center;gap:6px;margin-top:var(--s4);padding:var(--s2) 0;font-size:14px;color:var(--muted);text-decoration:none;font-weight:500}}
footer{{color:var(--muted);font-size:13px;text-align:center;padding:var(--s10) var(--s4) calc(var(--s10) + env(safe-area-inset-bottom,0px))}}
</style>
</head>
<body>
{SPRITE}
<header id="haut" class="wrap">
  <h1>Liste Édimbourg</h1>
  <p>Lieux cool dans une ville cool</p>
</header>
<nav class="wrap index" id="grille" aria-label="Quartiers">
{index}
</nav>

<div class="bar"><div class="wrap bar-in">
  <details class="pick quartier"><summary><span id="cur">Quartiers</span>{ICON_DOWN}</summary>
    <div class="panel"><nav class="index" aria-label="Quartiers">
{index}
    </nav></div>
  </details>
  <details class="pick type"><summary><span id="tcur">Tous les types</span>{ICON_DOWN}</summary>
    <div class="panel"><div class="types">
<button type="button" data-t="" class="on">Tous les types</button>
{types}
    </div></div>
  </details>
</div></div>

<main class="wrap" id="list">
{chr(10).join(sections)}
</main>
<footer>Notes et avis Google relevés le 27 novembre 2026.<br>Touche une fiche pour voir l'adresse et l'ouvrir dans Maps.</footer>

<script>
document.documentElement.classList.add("js");
(function(){{
  var cards = [].slice.call(document.querySelectorAll(".card"));
  var zones = [].slice.call(document.querySelectorAll(".zone"));
  var picks = [].slice.call(document.querySelectorAll(".pick"));
  var cur = document.getElementById("cur"), tcur = document.getElementById("tcur");
  function closeAll(except){{ picks.forEach(function(p){{ if (p !== except) p.open = false; }}); }}
  picks.forEach(function(p){{ p.addEventListener("toggle", function(){{ if (p.open) closeAll(p); }}); }});
  document.addEventListener("click", function(ev){{
    if (ev.target.closest(".panel a") || !ev.target.closest(".pick")) closeAll();
  }});
  // Filtre par type
  var btns = [].slice.call(document.querySelectorAll(".types button"));
  btns.forEach(function(b){{
    var t = b.dataset.t;
    if (t) b.disabled = !cards.some(function(c){{ return c.dataset.c === t; }});
    b.onclick = function(){{
      cards.forEach(function(c){{ c.hidden = !!t && c.dataset.c !== t; }});
      zones.forEach(function(z){{
        var n = z.querySelectorAll(".card:not([hidden])").length;
        z.hidden = !n;
        z.querySelector("h2 small").textContent = n + " lieu" + (n > 1 ? "x" : "");
        document.querySelectorAll('.index a[href="#' + z.id + '"]').forEach(function(a){{ a.hidden = !n; }});
      }});
      btns.forEach(function(x){{ x.classList.toggle("on", x === b); }});
      tcur.textContent = b.textContent;
      closeAll();
    }};
  }});
  // Le bouton des quartiers n'apparaît qu'une fois la grille du haut passée
  var html = document.documentElement, grille = document.getElementById("grille");
  function passe(){{ html.classList.toggle("passe", grille.getBoundingClientRect().bottom < 64); }}
  addEventListener("scroll", passe, {{passive: true}});
  addEventListener("resize", passe);
  passe();
  if (!("IntersectionObserver" in window)) return;
  // Nom du quartier affiché dans la barre
  var io = new IntersectionObserver(function(entries){{
    entries.forEach(function(en){{
      if (en.isIntersecting) cur.textContent = en.target.querySelector("h2").firstChild.textContent.trim();
    }});
  }}, {{rootMargin: "-80px 0px -70% 0px"}});
  zones.forEach(function(z){{ io.observe(z); }});
}})();
</script>
</body>
</html>
'''
open(out, "w", encoding="utf-8").write(page)
print(f"edimbourg.html écrit ({len(page) // 1024} Ko).")

# Version GitHub Pages (application iPhone) : même page + manifeste + mode hors connexion.
# edimbourg.html reste un fichier autonome ; index.html, manifest.webmanifest et sw.js servent au site.
PWA_HEAD = """<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icone-180.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="Édimbourg">
"""
PWA_JS = """<script>
if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js");
</script>
"""
site = page.replace("<title>", PWA_HEAD + "<title>", 1).replace("</body>", PWA_JS + "</body>", 1)
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(site)

# Le numéro de version change dès que la page, le manifeste ou une icône change : le téléphone récupère alors la nouvelle version.
h = hashlib.sha1(site.encode("utf-8"))
for f in ("manifest.webmanifest", "icone-180.png", "icone-192.png", "icone-512.png"):
    h.update(open(os.path.join(HERE, f), "rb").read())
version = h.hexdigest()[:10]
open(os.path.join(HERE, "sw.js"), "w", encoding="utf-8").write(f"""// Généré par build.py, ne pas modifier à la main.
const CACHE = "edimbourg-{version}";
const FILES = ["./", "index.html", "manifest.webmanifest", "icone-180.png", "icone-192.png", "icone-512.png"];
self.addEventListener("install", e => {{
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
}});
self.addEventListener("activate", e => {{
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
}});
// Réseau d'abord (pour avoir la dernière version), sinon la copie gardée sur le téléphone.
self.addEventListener("fetch", e => {{
  if (e.request.method !== "GET" || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(fetch(e.request).then(r => {{
    const copy = r.clone(); caches.open(CACHE).then(c => c.put(e.request, copy)); return r;
  }}).catch(() => caches.match(e.request, {{ignoreSearch: true}}).then(r => r || caches.match("index.html"))));
}});
""")
print("index.html et sw.js écrits (version site).")
