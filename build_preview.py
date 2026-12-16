"""Assemble la version de validation sans modifier la production."""
from pathlib import Path

source = Path('source-validation')
html = (source / 'index.html').read_text(encoding='utf-8')
css = (source / 'theme-ivoire.css').read_text(encoding='utf-8')
if html.count('</style>') != 1 or '<body>' not in html:
    raise SystemExit('Structure HTML inattendue: prévisualisation non publiée.')
if 'getAuthClient' not in html or 'startRealtime' not in html:
    raise SystemExit('Application Supabase attendue introuvable.')
html = html.replace('</style>', '\n/* THEME VALIDATION */\n' + css + '\n</style>', 1)
html = html.replace('content="#11100e"', 'content="#f7f3ec"', 1)
notice = ('<div role="status" style="position:sticky;top:0;z-index:10;'
          'padding:9px 12px;text-align:center;background:#fff1d9;'
          'color:#603a12;border-bottom:2px solid #a36a2a;'
          'font:600 13px system-ui,sans-serif">'
          '🟡 VALIDATION : base Supabase familiale partagée. '
          'Toute modification des recettes affecte aussi le site officiel.'</n          '</div>')
html = html.replace('<body>', '<body>' + notice, 1)
output = Path('site')
output.mkdir(exist_ok=True)
(output / 'index.html').write_text(html, encoding='utf-8')
print('Prévisualisation fonctionnelle assemblée depuis la branche validation.')
