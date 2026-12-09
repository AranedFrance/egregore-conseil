"""Génère les pages HTML du site EGREGORE Conseil.

Chaque page a son contenu dans src/pages/<fichier>.html ; ce script
y ajoute l'en-tête, le pied de page et les balises <head> communes,
puis écrit le résultat à la racine du dépôt (servi par GitHub Pages).

Usage : python build.py
"""
from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "src" / "pages"
SITE_URL = "https://www.egregoreconseil.com"

NAV = [
    ("cabinet.html", "Le Cabinet"),
    ("expertises.html", "Expertises"),
    ("domaines.html", "Domaines"),
    ("methode.html", "Méthode"),
    ("partenaires.html", "Partenaires"),
    ("contact.html", "Contact"),
]

PAGES = [
    ("index.html", "EGREGORE Conseil — Gestion de patrimoine indépendante à Strasbourg",
     "Cabinet indépendant de conseil en gestion de patrimoine depuis 2009 à Strasbourg : stratégie patrimoniale, fiscalité, investissements, transmission."),
    ("cabinet.html", "Le Cabinet — EGREGORE Conseil",
     "Cabinet indépendant fondé en 2009 à Strasbourg. Indépendance, objectivité, interprofessionnalité, transparence."),
    ("expertises.html", "Nos expertises — EGREGORE Conseil",
     "Conseil patrimonial et fiscal, sélection d'investissements, gestion de portefeuilles."),
    ("domaines.html", "Domaines d'intervention — EGREGORE Conseil",
     "Revenu, retraite, capital, prévoyance et trésorerie d'entreprise."),
    ("methode.html", "Notre méthode — EGREGORE Conseil",
     "Cinq étapes, de l'entretien préalable au suivi, et une rémunération transparente."),
    ("partenaires.html", "Partenaires & garanties — EGREGORE Conseil",
     "Assureurs, sociétés de gestion, promoteurs et réseau interprofessionnel. ORIAS, ANACOFI, RC Pro."),
    ("contact.html", "Contact — EGREGORE Conseil",
     "Prenez rendez-vous pour un premier entretien : à Strasbourg, partout en France ou en visio."),
    ("mentions-legales.html", "Mentions légales — EGREGORE Conseil", "Mentions légales du site EGREGORE Conseil."),
    ("honoraires.html", "Honoraires — EGREGORE Conseil", "Mode de rémunération et honoraires du cabinet EGREGORE Conseil."),
    ("confidentialite.html", "Confidentialité — EGREGORE Conseil", "Politique de confidentialité du site EGREGORE Conseil."),
    ("rgpd.html", "RGPD — EGREGORE Conseil", "Politique de protection des données personnelles d'EGREGORE Conseil."),
    ("design-pack.html", "Design pack — EGREGORE Conseil", "Logos, couleurs, typographies et papeterie d'EGREGORE Conseil."),
]

# Pages accessibles par lien direct seulement : hors menu, non indexées.
NOINDEX = {"design-pack.html"}

HEAD = """<!DOCTYPE html>
<html lang="fr" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0b0c0e">{robots}
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="assets/img/logo/egregore-favicon-512.png">
<link rel="icon" href="assets/img/logo/favicon.svg" type="image/svg+xml">
<link rel="icon" href="assets/img/logo/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="assets/img/logo/egregore-favicon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/site.css">
</head>
<body>
<a class="skip" href="#main">Aller au contenu</a>
<div class="progress" aria-hidden="true"></div>
"""

HEADER = """<header class="site-header">
  <div class="container">
    <a class="brand" href="index.html" aria-label="EGREGORE Conseil — accueil">
      <img src="assets/img/logo/egregore-logo-sans-devise-blanc.svg" alt="EGREGORE Conseil" width="190" height="46">
    </a>
    <button class="burger" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
    <nav class="nav" aria-label="Navigation principale">
{links}
      <a class="btn btn-primary" href="contact.html">Bilan patrimonial <span class="arrow">→</span></a>
    </nav>
  </div>
</header>
<main id="main">
"""

FOOTER = """</main>
<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-brand">
        <img src="assets/img/logo/egregore-logo-blanc.svg" alt="EGREGORE Conseil — Architecte de patrimoine" width="180" height="62">
        <p>Cabinet indépendant de conseil en gestion de patrimoine, fondé en 2009 à Strasbourg. Un interlocuteur unique pour l'ensemble de votre patrimoine.</p>
      </div>
      <div>
        <h4>Le cabinet</h4>
        <ul>
          <li><a href="cabinet.html">Qui sommes-nous</a></li>
          <li><a href="methode.html">Notre méthode</a></li>
          <li><a href="partenaires.html">Partenaires &amp; garanties</a></li>
          <li><a href="honoraires.html">Honoraires</a></li>
        </ul>
      </div>
      <div>
        <h4>Expertises</h4>
        <ul>
          <li><a href="expertises.html">Conseil patrimonial &amp; fiscal</a></li>
          <li><a href="expertises.html#investissements">Sélection d'investissements</a></li>
          <li><a href="expertises.html#portefeuilles">Gestion de portefeuilles</a></li>
          <li><a href="domaines.html">Domaines d'intervention</a></li>
        </ul>
      </div>
      <div>
        <h4>Coordonnées</h4>
        <ul>
          <li><a href="mailto:es@egregoreconseil.com">es@egregoreconseil.com</a></li>
          <li><a href="tel:+33614239607">06 14 23 96 07</a></li>
          <li>12, rue du Général Picquart<br>67000 Strasbourg</li>
        </ul>
      </div>
    </div>
    <p class="regul">EGREGORE Conseil, SARL au capital de 1 000 €, RCS Strasbourg 517 835 930. Immatriculée à l'ORIAS sous le n° 12 068 200 (courtier en assurance — COA, courtier en opérations de banque et services de paiement — COBSP). Membre de l'ANACOFI. Carte professionnelle CPI 6701 2016 000 013 996 délivrée par la CCI Alsace Eurométropole.</p>
    <div class="footer-bottom">
      <span>© <span data-year>2026</span> EGREGORE Conseil — Architecte de patrimoine</span>
      <nav aria-label="Informations légales">
        <a href="mentions-legales.html">Mentions légales</a>
        <a href="confidentialite.html">Confidentialité</a>
        <a href="rgpd.html">RGPD</a>
        <a href="honoraires.html">Honoraires</a>
      </nav>
    </div>
  </div>
</footer>
<script src="assets/js/site.js" defer></script>
</body>
</html>
"""


def hero_lines() -> str:
    """Lignes fuyantes façon immeuble vu en contre-plongée, tracées à l'ouverture."""
    vx, vy = 1080, -900
    paths = []
    for i, x in enumerate(range(-200, 1700, 105)):
        paths.append(
            f'<path pathLength="1" style="animation-delay:{0.15 + i * 0.06:.2f}s" d="M{x} 900 L{vx} {vy}"/>'
        )
    for i, y in enumerate([820, 700, 600, 515, 445]):
        paths.append(
            f'<path pathLength="1" style="animation-delay:{0.6 + i * 0.12:.2f}s" d="M0 {y} L1440 {y - 40}"/>'
        )
    paths.append(
        '<path class="accent" pathLength="1" style="animation-delay:1.1s;animation-duration:3.4s" '
        'd="M560 760 Q1010 792 1380 718 C1330 852 800 860 560 760 Z"/>'
    )
    return (
        '<svg class="hero-lines" viewBox="0 0 1440 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
        + "".join(paths)
        + "</svg>"
    )


def main() -> None:
    lines_svg = hero_lines()
    for fname, title, desc in PAGES:
        body = (SRC / fname).read_text(encoding="utf-8")
        body = body.replace("{{HERO_LINES}}", lines_svg)
        current = ' aria-current="page"'
        links = "\n".join(
            f'      <a href="{href}"{current if href == fname else ""}>{label}</a>'
            for href, label in NAV
        )
        url = SITE_URL + "/" + ("" if fname == "index.html" else fname)
        html = (
            HEAD.format(title=title, desc=desc, url=url,
                        robots='\n<meta name="robots" content="noindex, nofollow">' if fname in NOINDEX else "")
            + HEADER.format(links=links)
            + body
            + FOOTER
        )
        (ROOT / fname).write_text(html, encoding="utf-8")
        print("ok", fname)


if __name__ == "__main__":
    main()
