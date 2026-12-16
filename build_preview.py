"""Prévisualisation: base production + fonctionnalités personnelles, sans modifier la production."""
from pathlib import Path

source = Path('source-production')
html = (source / 'index.html').read_text(encoding='utf-8')
css = Path('personal_features.css').read_text(encoding='utf-8')
js = Path('personal_features.js').read_text(encoding='utf-8')

if html.count('</style>') != 1 or html.count('</script>') < 2:
    raise SystemExit('Structure de production inattendue; arrêt du déploiement.')
required = ('getAuthClient', 'startRealtime', 'googleLogin', 'function render()', 'const $=')
if not all(marker in html for marker in required):
    raise SystemExit('Fonction essentielle de production introuvable; arrêt du déploiement.')

# Corriger le filtre de notes dans l'extension de validation seulement.
bad = "personalRating==='8+'?rating>=8:rating>=5;"
good = "personalRating==='8+'?rating>=8:rating>=5);"
if js.count(bad) != 1:
    raise SystemExit('Expression de filtre inattendue : publication interrompue.')
js = js.replace(bad, good, 1)

# La version de production contient déjà le thème approuvé.
html = html.replace('</style>', '\n/* FONCTIONS PERSONNELLES - PREVISUALISATION */\n' + css + '\n</style>', 1)
# Injecter l'extension à la fin de l'IIFE, et jamais dans un appel intermédiaire.
end_marker = '\n})();\n</script>'
if html.count(end_marker) != 1:
    raise SystemExit('Point d’insertion JavaScript non reconnu; arrêt du déploiement.')
html = html.replace(end_marker, '\n' + js + end_marker, 1)

notice = ('<div role="status" style="position:sticky;top:0;z-index:10;'
          'padding:9px 12px;text-align:center;background:#fff1d9;'
          'color:#603a12;border-bottom:2px solid #a36a2a;'
          'font:600 13px system-ui,sans-serif">'
          '🟡 PRÉVISUALISATION : recettes familiales partagées avec la production. '
          'Collections et notes personnelles locales à cet appareil.'
          '</div>')
html = html.replace('<body>', '<body>' + notice, 1)
output = Path('site')
output.mkdir(exist_ok=True)
(output / 'index.html').write_text(html, encoding='utf-8')
print('Prévisualisation assemblée depuis la version de production.')
