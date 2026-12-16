"""Ajoute le favicon cocktail au site de prévisualisation seulement."""
from pathlib import Path
from shutil import copyfile
p=Path('site/index.html')
s=p.read_text(encoding='utf-8')
if s.count('</head>')!=1: raise SystemExit('En-tête HTML inattendu')
if 'rel="icon"' in s: raise SystemExit('Favicon déjà présent : vérifier avant de remplacer')
s=s.replace('</head>','<link rel="icon" type="image/svg+xml" href="./favicon.svg"></head>',1)
p.write_text(s,encoding='utf-8')
copyfile('favicon.svg','site/favicon.svg')
print('Favicon cocktail ajouté à la prévisualisation.')
