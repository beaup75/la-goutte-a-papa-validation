"""Ajustements visuels de la prévisualisation, sans toucher à la production."""
from pathlib import Path
p=Path('site/index.html')
s=p.read_text(encoding='utf-8')
assert s.count('</style>') == 1 and s.count('</body>') == 1
css='''
/* Recherche et commande des filtres dans la même rangée fixe */
#private .tabs{display:none!important}
.app>.top{flex-wrap:wrap}
#headerSearchSlot{order:3;flex:0 0 100%;width:100%;margin-top:9px;display:flex;align-items:stretch;gap:9px;min-width:0}
#headerSearchSlot[hidden]{display:none!important}
#headerSearchSlot #search{flex:1 1 auto;width:auto;min-width:0;background:var(--panel)}
#headerSearchSlot .personal-tools-toggle{flex:0 0 auto;margin:0;max-width:48%;white-space:normal;text-align:center;line-height:1.25}
#personalTools .personal-filters[hidden]{display:none!important}
#personalTools .personal-filters{margin-top:12px}
#personalTools #filter{width:100%;max-width:none}
#private .toolbar:empty{display:none!important}
@media(max-width:520px){.app>.top{gap:7px}#headerSearchSlot{margin-top:4px;gap:6px}.app>.top .brand{font-size:clamp(22px,5vw,29px)}#headerSearchSlot .personal-tools-toggle{font-size:11px;padding:7px 8px;max-width:46%}#headerSearchSlot #search{font-size:13px;padding:9px}}
'''
s=s.replace('</style>',css+'\n</style>',1)
js='''
(function(){
  const header=document.querySelector('.app>.top');
  const search=document.getElementById('search');
  const privateSection=document.getElementById('private');
  if(!header||!search||!privateSection)return;
  const slot=document.createElement('div');slot.id='headerSearchSlot';slot.hidden=true;
  header.appendChild(slot);slot.appendChild(search);
  const filter=document.getElementById('filter');
  const update=()=>{
    const shouldHide=privateSection.classList.contains('hidden');
    if(slot.hidden!==shouldHide)slot.hidden=shouldHide;
    const tools=document.getElementById('personalTools');
    if(tools&&!tools.dataset.collapsibleReady){
      const filters=tools.querySelector('.personal-filters');
      if(!filters)return;
      tools.dataset.collapsibleReady='1';
      filters.id='personalFiltersPanel';filters.hidden=true;
      if(filter){
        const label=document.createElement('label');
        label.textContent='Type de cocktail';label.appendChild(filter);
        filters.insertBefore(label,filters.firstChild);
      }
      const button=document.createElement('button');
      button.type='button';button.className='btn ghost small personal-tools-toggle';
      button.setAttribute('aria-controls',filters.id);
      button.setAttribute('aria-expanded','false');
      button.textContent='Afficher les filtres et tris ▾';
      button.addEventListener('click',()=>{
        filters.hidden=!filters.hidden;
        button.setAttribute('aria-expanded',String(!filters.hidden));
        button.textContent=filters.hidden?'Afficher les filtres et tris ▾':'Masquer les filtres et tris ▴';
      });
      slot.appendChild(button);
    }
  };
  const observer=new MutationObserver(update);
  observer.observe(privateSection,{attributes:true,attributeFilter:['class'],childList:true,subtree:true});
  update();
})();
'''
s=s.replace('</body>','<script>'+js+'</script></body>',1)
p.write_text(s,encoding='utf-8')
print('Commande Filtres et tris placée à droite de la recherche fixe.')
