# Site EGREGORE Conseil

Site statique, thème sombre, hébergé sur GitHub Pages.

- Contenu des pages : `src/pages/*.html`
- En-tête, pied de page et `<head>` communs : `build.py`
- Styles : `assets/css/site.css` — animations : `assets/js/site.js`

Après une modification dans `src/pages` ou `build.py` :

```
python build.py
```

puis commit et push : GitHub Pages publie automatiquement.
