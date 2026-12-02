"""ARCHIVA360 interactive demo (in-browser application)."""
from .core import Page, add, SITE


def build():
    body = f'''<div class="app">
<div class="demo-banner"><b>Démo interactive ARCHIVA360</b><span>Données d'exemple fictives. Tout reste dans votre navigateur : rien n'est envoyé à ADA. <span id="persist-note"></span></span>
<span class="sp"><a href="~/academy/niveau-6/">Exercices guidés (Academy, niveau 6)</a><a href="~/archiva360/">← Retour au site</a></span></div>
<aside class="side"><div class="brand"><i>A</i>ARCHIVA360</div><div class="org"><span>Espace</span><b>Organisation démo</b></div>
<nav class="nav" id="nav" aria-label="Modules"></nav><div class="foot">Démo · version MVP<br>Hébergement : votre navigateur</div></aside>
<div class="main"><div class="top"><form id="top-search" role="search"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg><label class="sr" for="top-q">Rechercher</label><input id="top-q" placeholder="Rechercher : « factures supérieures à 5 millions FCFA »…"></form>
<div class="who"><span class="av" id="who-av">AK</span><label for="who">Connecté en tant que</label><select id="who"></select></div></div>
<main class="content" id="view" aria-live="polite"><p class="sub">Chargement de la démo…</p></main></div></div>
<div id="drawer"></div><div class="toast" id="toast" role="status" hidden></div>
<noscript><p style="padding:20px">La démo ARCHIVA360 nécessite JavaScript.</p></noscript>'''
    add(Page("archiva360/demo-interactive", "Démo interactive ARCHIVA360", body,
             seo_title="Démo interactive ARCHIVA360 | ADA",
             description="Essayez ARCHIVA360 dans votre navigateur : import, OCR, recherche, empreintes, conservation, archives physiques, audit trail.",
             kind="app", nav="archiva360", search=False, body_class="archiva360-demo", extra_head=pwa_head(),
             scripts=f'<script src="~/{SITE["theme"]}assets/js/archiva360-demo.js?ver={SITE["version"]}"></script>' + pwa_script()))


def _aw_config():
    import json
    aw = SITE["appwrite"]
    cfg = {"endpoint": aw["endpoint"], "project": aw["project"], "team": aw["team"], "fn": aw.get("function", ""),
           "orgName": SITE["name"], "contact": SITE["email"]}
    return '<script type="application/json" id="aw-config">' + json.dumps(cfg, ensure_ascii=False) + '</script>'


def build_accounts():
    """Anciennes adresses du prototype de comptes : elles renvoient vers la connexion du produit."""
    url = SITE["app_login"]
    body = f'''<div class="auth">
<a class="auth-brand" href="~/"><i>A</i>ARCHIVA360</a>
<div class="auth-card"><h1>La connexion a changé d’adresse</h1>
<p class="sub">ARCHIVA360 est maintenant à l’adresse ci-dessous. Vous y êtes conduit automatiquement.</p>
<p><a class="btn" href="{url}">Se connecter à ARCHIVA360</a></p>
<p class="sub">Les comptes de l’ancien espace d’essai ne sont pas repris : votre administrateur vous communique vos identifiants.</p></div>
<p class="auth-foot"><a href="~/">← Retour au site African Digital Archives</a></p>
</div>'''
    head = f'<meta http-equiv="refresh" content="0; url={url}"><link rel="canonical" href="{url}">'
    for path, title in (("archiva360/connexion", "Connexion à ARCHIVA360"), ("archiva360/espace", "Espace ARCHIVA360")):
        add(Page(path, title, body, seo_title=title + " | ADA",
                 description="La connexion à ARCHIVA360 se fait désormais à l'adresse de votre organisation.",
                 kind="app", nav="archiva360", search=False, body_class="archiva360-demo archiva360-login", extra_head=head))


# ---------------------------------------------------------------------------
# Application installable (PWA) : manifeste, service worker, balises d'en-tête
# ---------------------------------------------------------------------------
APP_PAGES = ["archiva360/demo-interactive/"]


def pwa_head():
    up = SITE["uploads"]
    return (f'<link rel="manifest" href="~/archiva360/manifest.webmanifest">'
            '<meta name="theme-color" content="#0A1541">'
            '<meta name="mobile-web-app-capable" content="yes">'
            '<meta name="apple-mobile-web-app-capable" content="yes">'
            '<meta name="apple-mobile-web-app-title" content="ARCHIVA360">'
            '<meta name="apple-mobile-web-app-status-bar-style" content="default">'
            f'<link rel="apple-touch-icon" href="~/{up}archiva360-app-180.png">')


def pwa_script():
    return f'<script src="~/{SITE["theme"]}assets/js/archiva360-pwa.js?ver={SITE["version"]}"></script>'


def write_pwa(root):
    import json
    import os
    up = "../" + SITE["uploads"]
    manifest = {
        "id": "./demo-interactive/",
        "name": "Démo ARCHIVA360",
        "short_name": "Démo ARCHIVA360",
        "description": "La démo interactive d'ARCHIVA360 par African Digital Archives. Ce n'est pas le produit : ses données restent dans votre navigateur.",
        "lang": "fr",
        "dir": "ltr",
        "start_url": "./demo-interactive/",
        "scope": "./",
        "display": "standalone",
        "orientation": "any",
        "background_color": "#0A1541",
        "theme_color": "#0A1541",
        "categories": ["business", "productivity"],
        "icons": [
            {"src": up + "archiva360-app-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
            {"src": up + "archiva360-app-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
            {"src": up + "archiva360-app-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
        ],
        "shortcuts": [
            {"name": "Démo interactive", "url": "./demo-interactive/"},
        ],
    }
    with open(os.path.join(root, "archiva360/manifest.webmanifest"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    theme, v = "../" + SITE["theme"], SITE["version"]
    precache = ["./demo-interactive/", "./manifest.webmanifest",
                f"{theme}assets/css/archiva360-demo.css?ver={v}",
                f"{theme}assets/js/archiva360-pwa.js?ver={v}", f"{theme}assets/js/archiva360-demo.js?ver={v}",
                f"{theme}assets/fonts/inter-latin.woff2", up + "archiva360-app-192.png", up + "archiva360-app-180.png",
                "../wp-content/uploads/2026/09/cropped-ada-icon-32x32.png"]
    sw = f"""// ARCHIVA360 — service worker (généré par tools/build.py, ne pas modifier à la main).
// Pages : réseau d'abord, copie locale si hors connexion. Fichiers du thème : copie locale, mise à jour en arrière-plan.
const CACHE = 'archiva360-v{v}';
const PRECACHE = {json.dumps(precache, indent=2)};

self.addEventListener('install', e => {{
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(PRECACHE)).then(() => self.skipWaiting()));
}});

self.addEventListener('activate', e => {{
  e.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => k.startsWith('archiva360-') && k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
}});

self.addEventListener('fetch', e => {{
  const req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== self.location.origin) return;
  if (req.mode === 'navigate') {{
    e.respondWith(fetch(req).then(res => {{
      if (res.ok) {{ const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); }}
      return res;
    }}).catch(() => caches.match(req, {{ ignoreSearch: true }})
      .then(hit => hit || caches.match('./demo-interactive/'))));
    return;
  }}
  e.respondWith(caches.match(req).then(hit => {{
    const net = fetch(req).then(res => {{
      if (res.ok) {{ const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); }}
      return res;
    }});
    if (hit) {{ net.catch(() => {{}}); return hit; }}
    return net;
  }}));
}});
"""
    with open(os.path.join(root, "archiva360/sw.js"), "w", encoding="utf-8") as f:
        f.write(sw)
