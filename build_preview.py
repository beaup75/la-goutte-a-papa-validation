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

bad = "personalRating==='8+'?rating>=8:rating>=5;"
good = "personalRating==='8+'?rating>=8:rating>=5);"
if js.count(bad) != 1:
    raise SystemExit('Expression de filtre inattendue : publication interrompue.')
js = js.replace(bad, good, 1)

nav_end = '<button id="addNav">＋ Ajouter</button></nav>'
if html.count(nav_end) != 1:
    raise SystemExit('Navigation de production inattendue : publication interrompue.')
html = html.replace(nav_end, '<button id="addNav">＋ Ajouter</button><button id="settingsNav" type="button">⚙ Paramètres</button></nav>', 1)

# Le bouton existant de profil conserve son identifiant, donc son formulaire d'édition.
# Le bouton de déconnexion est déplacé dans le menu plutôt que supprimé.
account_end = '<button id="logout" class="btn ghost small">Déconnexion</button></div></header>'
if html.count(account_end) != 1:
    raise SystemExit('Barre de compte inattendue : publication interrompue.')
html = html.replace(account_end, '<div id="accountMenu" class="account-menu hidden" role="menu" aria-label="Options du compte"><button id="accountEdit" type="button" role="menuitem">✎ Personnaliser mon profil</button><button id="logout" type="button" role="menuitem">↪ Se déconnecter</button></div></div></header>', 1)

css += '''
/* Actions principales centralisées dans le pied de page */
#private>.intro>.row{display:none!important}
.bottom{flex-wrap:nowrap;gap:clamp(1px,1.5vw,10px);padding:10px 5px}
.bottom button{padding:8px clamp(4px,1.6vw,15px);font-size:clamp(11px,2.7vw,15px);white-space:nowrap}
/* Un seul bouton de compte et menu accessible */
#accountBar{position:relative;min-width:0}
#accountBar #profile{max-width:min(76vw,330px);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#accountBar #displayName{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.account-menu{position:absolute;right:0;top:calc(100% + 8px);z-index:20;min-width:min(280px,90vw);padding:7px;background:var(--panel);border:1px solid var(--line);border-radius:12px;box-shadow:0 12px 28px #0003}
.account-menu button{display:block;width:100%;padding:12px;text-align:left;color:#50351d;background:transparent;border:0;border-radius:8px;font-weight:600}
.account-menu button:hover,.account-menu button:focus-visible{background:#f4e9d9;outline:2px solid var(--gold)}
'''
js += '''
// Le pied de page réutilise le panneau Paramètres existant.
$('settingsNav').addEventListener('click',()=>$('settings').click());
// Un seul bouton de compte, affichant le nom complet fourni par Supabase.
const accountButton=$('profile'),accountMenu=$('accountMenu');
accountButton.setAttribute('aria-haspopup','menu');
accountButton.setAttribute('aria-expanded','false');
function closeAccountMenu(){accountMenu.classList.add('hidden');accountButton.setAttribute('aria-expanded','false')}
function toggleAccountMenu(){const opening=accountMenu.classList.contains('hidden');accountMenu.classList.toggle('hidden',!opening);accountButton.setAttribute('aria-expanded',String(opening));if(opening)$('accountEdit').focus()}
// Conserver la fonction d'édition originale en la réutilisant depuis le menu.
const editProfile=accountButton.onclick;
accountButton.onclick=toggleAccountMenu;
$('accountEdit').onclick=()=>{closeAccountMenu();editProfile()};
$('logout').addEventListener('click',closeAccountMenu);
document.addEventListener('click',e=>{if(!$('accountBar').contains(e.target))closeAccountMenu()});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!accountMenu.classList.contains('hidden')){closeAccountMenu();accountButton.focus()}});
'''

html = html.replace('</style>', '\n/* FONCTIONS PERSONNELLES - PREVISUALISATION */\n' + css + '\n</style>', 1)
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
print('Prévisualisation assemblée depuis la production, avec menu de compte unifié.')
