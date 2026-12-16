"""Ajustements visuels de la prévisualisation, sans toucher à la production."""
from pathlib import Path
p=Path('site/index.html')
s=p.read_text(encoding='utf-8')
assert s.count('</style>') == 1 and s.count('</body>') == 1
css='''
/* Recherche fixe et filtres facultatifs */
#private .tabs{display:none!important}
.app>.top{flex-wrap:wrap}
#headerSearchSlot{order:3;flex:0 0 100%;width:100%;margin-top:9px}
#headerSearchSlot #search{width:100%;max-width:100%;background:var(--panel)}
#headerSearchSlot[hidden]{display:none!important}
#personalTools .personal-filters[hidden]{display:none!important}
#personalTools .personal-tools-toggle{margin-top:10px}
#personalTools .personal-filters{margin-top:12px}
#personalTools #filter{width:100%;max-width:none}
#private .toolbar:empty{display:none!important}
@media(max-width:520px){.app>.top{gap:7px}#headerSearchSlot{margin-top:4px}.app>.top .brand{font-size:clamp(22px,5vw,29px)}}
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
  const personal=()=>document.getElementById('personalTools');
  const update=()=>{
    slot.hidden=privateSection.classList.contains('hidden');
    const tools=personal();
    if(tools&&!tools.dataset.collapsibleReady){
      tools.dataset.collapsibleReady='1';
      const filters=tools.querySelector('.personal-filters');
      const button=document.createElement('button');
      button.type='button';button.className='btn ghost small personal-tools-toggle';
      button.setAttribute('aria-expanded','false');
      button.textContent='Afficher les filtres et tris ▾';
      if(filters){
        filters.id='personalFiltersPanel';filters.hidden=true;
        if(filter){
          const label=document.createElement('label');
          label.textContent='Type de cocktail';
          label.appendChild(filter);
          filters.insertBefore(label,filters.firstChild);
        }
        button.setAttribute('aria-controls',filters.id);
        button.addEventListener('click',()=>{
          filters.hidden=!filters.hidden;
          button.setAttribute('aria-expanded',String(!filters.hidden));
          button.textContent=filters.hidden?'Afficher les filtres et tris ▾':'Masquer les filtres et tris ▴';
        });
        tools.querySelector('.row')?.after(button);
      }
    }
  };
  const observer=new MutationObserver(update);
  observer.observe(privateSection,{attributes:true,attributeFilter:['class']});
  observer.observe(privateSection,{childList:true,subtree:true});
  update();
})();
'''
s=s.replace('</body>','<script>'+js+'</script></body>',1)
p.write_text(s,encoding='utf-8')
print('Type de cocktail déplacé dans Filtres et tris, recherche fixe conservée.')
