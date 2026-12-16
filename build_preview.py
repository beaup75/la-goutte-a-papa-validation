"""Construit la prévisualisation depuis la branche validation, avec extensions personnelles."""
from pathlib import Path
source = Path('source-validation')
html = (source / 'index.html').read_text(encoding='utf-8')
css = (source / 'theme-ivoire.css').read_text(encoding='utf-8')
extra_css = Path('personal_features.css').read_text(encoding='utf-8')
extra_js = Path('personal_features.js').read_text(encoding='utf-8')
if html.count('</style>') != 1 or html.count('})();') != 1 or '<body>' not in html:
    raise SystemExit('Structure HTML inattendue. Prévisualisation non publiée.')
if not all(x in html for x in ('getAuthClient','startRealtime','googleLogin','function render()')):
    raise SystemExit('Application Supabase attendue introuvable.')
html = html.replace('</style>', '\n/* THEME VALIDATION */\n' + css + '\n' + extra_css + '\n</style>', 1)
html = html.replace('content="#11100e"', 'content="#f7f3ec"', 1)
html = html.replace('})();', extra_js + '\n})();', 1)
notice = ('<div role="status" style="position:sticky;top:0;z-index:10;'
          'padding:9px 12px;text-align:center;background:#fff1d9;'
          'color:#603a12;border-bottom:2px solid #a36a2a;'
          'font:600 13px system-ui,sans-serif">'
          '🟡 VALIDATION : recettes familiales partagées avec la production. '
          'Collections et notes personnelles locales à cet appareil.'</n          '</div>')
html = html.replace('<body>', '<body>' + notice, 1)
output = Path('site')
output.mkdir(exist_ok=True)
(output / 'index.html').write_text(html, encoding='utf-8')
print('Prévisualisation avec collections, favoris, notes et filtres préparée.')
