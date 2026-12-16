
// Extension de validation : préférences personnelles par compte et par navigateur.
// Ne modifie jamais les recettes partagées dans Supabase.
const personalKey=()=> 'goutte-personal-v1-'+(session?.user?.id||'guest');
let personal={collections:[],ratings:{},assignments:{}};
let personalCollection='all',personalRating='all',personalSort='name-asc',personalFavOnly=false;
function loadPersonal(){try{const x=JSON.parse(localStorage.getItem(personalKey()));personal=x&&typeof x==='object'?{collections:Array.isArray(x.collections)?x.collections:[],ratings:x.ratings||{},assignments:x.assignments||{}}:{collections:[],ratings:{},assignments:{}}}catch{personal={collections:[],ratings:{},assignments:{}}}}
function savePersonal(){localStorage.setItem(personalKey(),JSON.stringify(personal));render()}
function ensurePersonalUi(){
 const parent=$('private');if(!parent||$('personalTools'))return;
 const block=document.createElement('section');block.id='personalTools';block.className='personal-tools';
 block.innerHTML='<div class="row between"><div><div class="tag">Mon espace personnel</div><h2 style="font:25px Georgia,serif;margin:6px 0">Mes collections et mes notes</h2></div><button type="button" class="btn ghost small" id="manageCollections">Gérer mes collections</button></div><div class="personal-filters"><label>Collection<select id="personalCollection" class="field"><option value="all">Toutes mes collections</option><option value="none">Sans collection</option></select></label><label>Note<select id="personalRating" class="field"><option value="all">Toutes les notes</option><option value="unrated">Non notées</option><option value="rated">Déjà notées</option><option value="8+">8 à 10</option><option value="5+">5 à 10</option></select></label><label>Trier par<select id="personalSort" class="field"><option value="name-asc">Nom A à Z</option><option value="name-desc">Nom Z à A</option><option value="rating-desc">Meilleure note</option><option value="rating-asc">Plus faible note</option><option value="servings-asc">Portions croissantes</option><option value="servings-desc">Portions décroissantes</option><option value="type">Catégorie</option></select></label><label class="personal-checkbox"><input id="personalFavOnly" type="checkbox"> Mes favoris seulement</label></div><p class="muted" style="margin:8px 0 0;font-size:12px">Les notes et collections de cette prévisualisation sont privées à votre compte sur cet appareil. Elles ne sont pas encore synchronisées entre appareils.</p>';
 const toolbar=parent.querySelector('.toolbar');parent.insertBefore(block,toolbar);
 $('personalCollection').onchange=e=>{personalCollection=e.target.value;render()};
 $('personalRating').onchange=e=>{personalRating=e.target.value;render()};
 $('personalSort').onchange=e=>{personalSort=e.target.value;render()};
 $('personalFavOnly').onchange=e=>{personalFavOnly=e.target.checked;render()};
 $('manageCollections').onclick=managePersonalCollections;
}
function syncPersonalCollectionOptions(){const el=$('personalCollection');if(!el)return;const previous=personalCollection;el.innerHTML='<option value="all">Toutes mes collections</option><option value="none">Sans collection</option>'+personal.collections.map(c=>'<option value="'+esc(c.id)+'">'+esc(c.name)+'</option>').join('');if(![...el.options].some(o=>o.value===previous))personalCollection='all';el.value=personalCollection}
function personalApply(){
 if(!session?.user?.id||!loaded)return;
 ensurePersonalUi();syncPersonalCollectionOptions();
 const grid=$('grid');const cards=[...grid.querySelectorAll('.card[data-id]')];const favs=new Set(favorites());
 cards.forEach(card=>{
  const id=card.dataset.id;const r=recipes.find(x=>String(x.id)===id);if(!r)return;
  const rating=Number(personal.ratings[id])||0;
  const assigned=Array.isArray(personal.assignments[id])?personal.assignments[id]:[];
  const passCollection=personalCollection==='all'||(personalCollection==='none'?!assigned.length:assigned.includes(personalCollection));
  const passRating=personalRating==='all'||(personalRating==='unrated'?!rating:personalRating==='rated'?rating>0:personalRating==='8+'?rating>=8:rating>=5;
  card.classList.toggle('hidden',!(passCollection&&passRating&&(!personalFavOnly||favs.has(id))));
  let bar=card.querySelector('.personal-card-actions');if(!bar){bar=document.createElement('div');bar.className='personal-card-actions';card.querySelector('.cardbody')?.append(bar)}
  bar.innerHTML='<button type="button" class="personal-action" data-rate="'+esc(id)+'" aria-label="Noter cette recette">★ '+(rating?rating+'/10':'Noter')+'</button><button type="button" class="personal-action" data-collections="'+esc(id)+'" aria-label="Organiser cette recette">▦ Collections'+(assigned.length?' ('+assigned.length+')':'')+'</button>';
 });
 const visible=cards.filter(c=>!c.classList.contains('hidden'));
 const sorters={
  'name-asc':(a,b)=>a.name.localeCompare(b.name,'fr'),
  'name-desc':(a,b)=>b.name.localeCompare(a.name,'fr'),
  'rating-desc':(a,b)=>b.rating-a.rating||a.name.localeCompare(b.name,'fr'),
  'rating-asc':(a,b)=>a.rating-b.rating||a.name.localeCompare(b.name,'fr'),
  'servings-asc':(a,b)=>a.servings-b.servings,
  'servings-desc':(a,b)=>b.servings-a.servings,
  'type':(a,b)=>a.type.localeCompare(b.type,'fr')||a.name.localeCompare(b.name,'fr')};
 const data=c=>{const r=recipes.find(x=>String(x.id)===c.dataset.id)||{};return {node:c,name:String(r.name||''),rating:Number(personal.ratings[c.dataset.id])||0,servings:Number(r.servings)||1,type:String(r.type||'')}};
 visible.map(data).sort(sorters[personalSort]||sorters['name-asc']).forEach(x=>grid.append(x.node));
 const counter=$('count');if(counter)counter.textContent=visible.length+' RECETTE'+(visible.length>1?'S':'');
}
function personalRatingDialog(id){const r=recipes.find(x=>String(x.id)===id);if(!r)return;const current=Number(personal.ratings[id])||0;
 show('<div class="tag">Note personnelle</div><h2>'+esc(r.name)+'</h2><form id="personalRateForm" class="form"><label>Ma note sur 10<select class="field" name="rating"><option value="0">Aucune note</option>'+Array.from({length:10},(_,i)=>'<option value="'+(i+1)+'" '+(current===i+1?'selected':'')+'>'+(i+1)+'/10</option>').join('')+'</select></label><button class="btn" type="submit">Enregistrer ma note</button></form>');
 $('personalRateForm').onsubmit=e=>{e.preventDefault();const n=Number(e.target.elements.rating.value);if(!Number.isInteger(n)||n<0||n>10)return;if(n)personal.ratings[id]=n;else delete personal.ratings[id];close();savePersonal()};
}
function personalAssignDialog(id){const r=recipes.find(x=>String(x.id)===id);if(!r)return;const current=new Set(personal.assignments[id]||[]);
 show('<div class="tag">Classement personnel</div><h2>'+esc(r.name)+'</h2><form id="personalAssignForm" class="form">'+(personal.collections.length?personal.collections.map(c=>'<label class="personal-check"><input type="checkbox" name="collection" value="'+esc(c.id)+'" '+(current.has(c.id)?'checked':'')+'> '+esc(c.name)+'</label>').join(''):'<p class="muted">Créez d’abord une collection dans « Gérer mes collections ».</p>')+'<button class="btn" type="submit">Enregistrer mes collections</button></form>');
 $('personalAssignForm').onsubmit=e=>{e.preventDefault();const ids=[...e.target.querySelectorAll('input[name="collection"]:checked')].map(x=>x.value);if(ids.length)personal.assignments[id]=ids;else delete personal.assignments[id];close();savePersonal()};
}
function managePersonalCollections(){show('<div class="tag">Mes collections</div><h2>Organiser mes recettes</h2><form id="personalCreateForm" class="form"><label>Nom de la nouvelle collection<input class="field" name="name" maxlength="60" required placeholder="Ex. Soirées entre amis"></label><button class="btn" type="submit">Créer la collection</button></form><div id="personalCollectionList" style="margin-top:18px"></div>');
 const draw=()=>{const list=$('personalCollectionList');if(!list)return;list.innerHTML=personal.collections.length?personal.collections.map(c=>'<div class="row between" style="padding:9px 0;border-bottom:1px solid var(--line)"><strong>'+esc(c.name)+'</strong><button type="button" class="btn ghost small" data-delete-collection="'+esc(c.id)+'">Supprimer</button></div>').join(''):'<p class="muted">Aucune collection pour le moment.</p>'};draw();
 $('personalCreateForm').onsubmit=e=>{e.preventDefault();const input=e.target.elements.name;const name=input.value.trim();if(!name||name.length>60||personal.collections.some(c=>c.name.toLocaleLowerCase('fr')===name.toLocaleLowerCase('fr')))return alert('Nom vide ou déjà utilisé.');personal.collections.push({id:'c'+Date.now().toString(36)+Math.random().toString(36).slice(2,7),name});input.value='';savePersonal();draw()};
 $('personalCollectionList').onclick=e=>{const b=e.target.closest('[data-delete-collection]');if(!b)return;const id=b.dataset.deleteCollection;if(!confirm('Supprimer cette collection personnelle ?'))return;personal.collections=personal.collections.filter(c=>c.id!==id);for(const key of Object.keys(personal.assignments))personal.assignments[key]=personal.assignments[key].filter(x=>x!==id);if(personalCollection===id)personalCollection='all';savePersonal();draw()};
}
const originalPersonalRender=render;
render=function(){originalPersonalRender();personalApply()};
$('grid').addEventListener('click',e=>{const b=e.target.closest('[data-rate],[data-collections]');if(!b)return;e.preventDefault();e.stopImmediatePropagation();if(b.dataset.rate)personalRatingDialog(b.dataset.rate);else personalAssignDialog(b.dataset.collections)},true);
let lastPersonalUser='';
const personalSessionWatcher=setInterval(()=>{const id=session?.user?.id||'';if(id!==lastPersonalUser){lastPersonalUser=id;loadPersonal();personalCollection='all';personalRating='all';personalSort='name-asc';personalFavOnly=false;render()}},900);
