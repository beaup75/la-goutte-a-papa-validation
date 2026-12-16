"""Personnalisation visuelle appliquée au HTML généré de prévisualisation seulement."""
from pathlib import Path
p = Path('site/index.html')
s = p.read_text(encoding='utf-8')
old = 'La Goutte à Papa <span style="color:var(--gold)">✦</span>'
new = 'Mes recettes préférées <span style="color:var(--gold)" aria-label="cocktail" role="img">🍸</span>'
if s.count(old) != 1:
    raise SystemExit('Titre de production inattendu : publication interrompue')
s = s.replace(old, new, 1)
# Le bloc personnel est toujours créé par l'application pour initialiser ses filtres.
# Une fois les filtres déplacés dans l'en-tête et le bouton Collections dans le pied de page,
# il devient un conteneur technique invisible, sans retirer aucune fonctionnalité.
if 'headerControlsReady' not in s or 'personalTools' not in s:
    raise SystemExit('Contrôles personnels non intégrés : publication interrompue')
css = '''
/* Nettoyage du bloc personnel redondant après déplacement de ses commandes */
#private #personalTools{display:none!important}
.app>.top .brand{font-size:clamp(21px,4vw,36px);line-height:1.15}
@media(max-width:420px){.app>.top .brand{font-size:clamp(20px,5.2vw,25px)}}
'''
if s.count('</style>') != 1:
    raise SystemExit('Style HTML inattendu')
s = s.replace('</style>', css + '\n</style>', 1)
p.write_text(s, encoding='utf-8')
print('Titre remplacé et bloc personnel masqué; filtres et collections conservés.')
