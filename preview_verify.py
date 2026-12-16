"""Verifie le HTML de previsualisation et affiche une version identifiable."""
from pathlib import Path
p=Path('site/index.html')
s=p.read_text(encoding='utf-8')
checks=['id="headerSearchSlot"','id="personalFiltersPanel"','▦ Collections','id="accountMenu"','position:sticky','personalTools']
# Deux premiers identifiants sont crees dynamiquement par le script.
checks=['headerSearchSlot','personalFiltersPanel','▦ Collections','accountMenu','position:sticky','personalTools']
for marker in checks:
    if marker not in s: raise SystemExit('Previsualisation incomplete : '+marker)
version='VALIDATION UI 2026-12-16 B'
if '<body>' not in s: raise SystemExit('Balise body absente')
s=s.replace('<body>','<body data-preview-version="2026-12-16-b">',1)
s=s.replace('</body>','<div id="previewBuildTag" aria-label="Version de previsualisation" style="position:relative;text-align:center;padding:12px 10px 95px;font:11px system-ui;color:#705638">'+version+'</div></body>',1)
p.write_text(s,encoding='utf-8')
print('Version de previsualisation identifiable : '+version)
