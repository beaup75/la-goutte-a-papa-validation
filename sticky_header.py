"""Rend l'entête fixe au défilement sans changer le site de production."""
from pathlib import Path
p=Path('site/index.html')
s=p.read_text(encoding='utf-8')
assert s.count('</style>') == 1 and 'class="top"' in s
css='''
/* Entête toujours visible pendant le défilement */
.app>.top{
 position:sticky;
 top:0;
 z-index:30;
 background:#f7f3ec;
 background:color-mix(in srgb,var(--bg) 96%,white 4%);
 border-bottom:1px solid var(--line);
 padding:12px 10px;
 margin:-12px -10px 0;
 border-radius:0 0 12px 12px;
 box-shadow:0 6px 16px rgba(65,43,20,.10);
}
@supports (backdrop-filter:blur(10px)){
 .app>.top{background:rgba(247,243,236,.96);backdrop-filter:blur(10px)}
}
@media(max-width:520px){.app>.top{padding:10px 8px;margin:-10px -8px 0}}
@media print{.app>.top{position:static;box-shadow:none}}
'''
s=s.replace('</style>',css+'\n</style>',1)
p.write_text(s,encoding='utf-8')
print('Entête fixe intégré à la prévisualisation.')
