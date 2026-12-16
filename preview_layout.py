"""Adapte la prévisualisation sans modifier la production."""
from pathlib import Path
p=Path('site/index.html')
s=p.read_text(encoding='utf-8')
assert s.count('</style>')==1 and s.count('</body>')==1
css='''
#private .tabs{display:none!important}
.app>.top{flex-wrap:wrap}
#headerSearchSlot{order:3;flex:0 0 100%;width:100%;margin-top:9px;display:flex;align-items:stretch;gap:9px;min-width:0}
#headerSearchSlot[hidden]{display:none!important}
#headerSearchSlot #search{flex:1;min-width:0;width:auto;background:var(--panel)}
#headerSearchSlot .personal-tools-toggle{flex:0 0 auto;max-width:48%;white-space:normal;line-height:1.25}
#personalFiltersPanel{order:4;flex:0 0 100%;width:100%;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;padding:12px;background:var(--panel);border:1px solid var(--line);border-radius:12px;max-height:45vh;overflow:auto}
#personalFiltersPanel[hidden]{display:none!important}
#personalFiltersPanel label{display:grid;gap:5px;min-width:0;font-size:13px;color:var(--muted)}
#personalFiltersPanel .personal-checkbox{display:flex;align-items:center;grid-column:1/-1}
#personalFiltersPanel .field{width:100%;min-width:0}
#private .toolbar:empty{display:none!important}
@media(max-width:640px){#personalFiltersPanel{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:520px){#headerSearchSlot{gap:6px}#headerSearchSlot .personal-tools-toggle{font-size:11px;padding:7px;max-width:46%}#headerSearchSlot #search{font-size:13px;padding:9px}}
@media(max-width:370px){#personalFiltersPanel{grid-template-columns:1fr}}
'''
s=s.replace('</style>',css+'\n</style>',1)
js='''
(function(){
 const header=document.querySelector('.app>.top'),search=document.getElementById('search'),privateSection=document.getElementById('private'),bottom=document.getElementById('bottom');
 if(!header||!search||!privateSection||!bottom)return;
 const slot=document.createElement('div');slot.id='headerSearchSlot';slot.hidden=true;header.appendChild(slot);slot.appendChild(search);
 const filter=document.getElementById('filter');
 function update(){
  const hide=privateSection.classList.contains('hidden');slot.hidden=hide;
  const tools=document.getElementById('personalTools');if(!tools||tools.dataset.headerControlsReady)return;
  const filters=tools.querySelector('.personal-filters'),manage=document.getElementById('manageCollections');if(!filters||!manage)return;
  tools.dataset.headerControlsReady='1';
  const home=document.getElementById('homeNav');if(home)home.remove();
  manage.className='';manage.textContent='▦ Collections';
  const fav=document.getElementById('favNav');bottom.insertBefore(manage,fav||bottom.firstChild);
  filters.id='personalFiltersPanel';filters.hidden=true;
  if(filter){const label=document.createElement('label');label.textContent='Type de cocktail';label.appendChild(filter);filters.insertBefore(label,filters.firstChild)}
  header.appendChild(filters);
  const button=document.createElement('button');button.type='button';button.className='btn ghost small personal-tools-toggle';
  button.setAttribute('aria-controls',filters.id);button.setAttribute('aria-expanded','false');button.textContent='Afficher les filtres et tris ▾';
  button.addEventListener('click',()=>{const open=filters.hidden;filters.hidden=!open;button.setAttribute('aria-expanded',String(open));button.textContent=open?'Masquer les filtres et tris ▴':'Afficher les filtres et tris ▾'});
  slot.appendChild(button);
 }
 const observer=new MutationObserver(update);observer.observe(privateSection,{attributes:true,attributeFilter:['class'],childList:true,subtree:true});update();
})();
'''
s=s.replace('</body>','<script>'+js+'</script></body>',1)
p.write_text(s,encoding='utf-8')
print('Navigation Collections et panneau de filtres dans entete fixe integres.')
