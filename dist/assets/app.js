const menu=document.querySelector('.mobilemenu'),nav=document.querySelector('.nav');menu?.addEventListener('click',()=>{let open=nav.classList.toggle('open');menu.setAttribute('aria-expanded',String(open))});nav?.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{nav.classList.remove('open');menu?.setAttribute('aria-expanded','false')}));
const form=document.querySelector('#request');
let setService,setLocation;
if(form){
 const en=document.documentElement.lang==='en',service=form.querySelector('#service'),to=form.querySelector('#destination'),toLabel=form.querySelector('[for=destination-choice]');
 function updateFields(){
  const hire=['chauffeur','event'].includes(service.value);
  document.querySelectorAll('[data-quick-service]').forEach(a=>a.classList.toggle('active',a.dataset.quickService===service.value));
  toLabel.textContent=hire?(en?'Itinerary / duration':'Güzergâh / süre'):(en?'Destination':'Nereye?');
  to.setAttribute('aria-label',toLabel.textContent);
  to.placeholder=hire?(en?'e.g. Ephesus, full day':'Örn. Efes, tam gün'):(en?'Hotel or address':'Otel veya adres');
  document.querySelector('.confirmation')?.classList.remove('show');
 }
 setService=(value)=>{if([...service.options].some(o=>o.value===value))service.value=value;updateFields()};
 service.addEventListener('change',updateFields);
 const locationControls={};
 for(const key of ['origin','destination']){
  const choice=form.querySelector('#'+key+'-choice'),input=form.querySelector('#'+key);
  locationControls[key]={choice,input};
  choice.addEventListener('change',()=>{
   const custom=choice.value==='custom';
   input.hidden=!custom;input.required=custom;
   input.value=custom?'':choice.value;
   if(custom)input.focus();
   document.querySelector('.confirmation')?.classList.remove('show');
  });
 }
 const normalize=value=>value.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/ı/g,'i').replace(/[–—-]/g,' ').trim();
 setLocation=(key,value)=>{
  const {choice,input}=locationControls[key],normalized=normalize(value);
  const airport=[...choice.options].find(o=>o.dataset.code&&[o.value,o.textContent,o.dataset.code].some(v=>normalize(v)===normalized));
  choice.value=airport?airport.value:value?'custom':'';
  input.hidden=choice.value!=='custom';input.required=!input.hidden;
  input.value=airport?airport.value:value;
 };
 const query=new URLSearchParams(location.search);
 setService(query.get('service')||(query.get('mode')==='hire'?'event':query.get('mode')==='transfer'?'airport':''));
 if(query.get('from'))setLocation('origin',query.get('from'));
 if(query.get('to'))setLocation('destination',query.get('to'));
 const pax=form.querySelector('#pax'),suggestion=form.querySelector('#pax-suggestion');
 function vehicleSuggestion(){
  const n=Number(pax.value);
  if(!pax.value||!pax.validity.valid||n<1){suggestion.textContent='';return;}
  const chosen=n<=5?'Vito / VIP Vito':n<=10?'Sprinter':en?'Group vehicle / multiple vehicles':'Grup aracı / birden fazla araç';
  suggestion.textContent=(en?'Suggested: ':'Önerilen: ')+chosen;
  return chosen;
 }
 pax.addEventListener('input',vehicleSuggestion);vehicleSuggestion();
 const date=form.querySelector('#date'),local=new Date();local.setMinutes(local.getMinutes()-local.getTimezoneOffset());date.min=local.toISOString().slice(0,16);
 form.addEventListener('input',()=>document.querySelector('.confirmation')?.classList.remove('show'));
 form.addEventListener('submit',e=>{
  e.preventDefault();const value=new FormData(form),label=service.selectedOptions[0].textContent;
  const lines=en?['Private transport request','Service: '+label,'Pickup: '+value.get('origin'),'Destination / itinerary: '+value.get('destination'),'Date: '+value.get('date').replace('T',' '),'Passengers: '+value.get('pax')]:['Özel ulaşım talebi','Hizmet: '+label,'Alış: '+value.get('origin'),'Varış / güzergâh: '+value.get('destination'),'Tarih: '+value.get('date').replace('T',' '),'Yolcu: '+value.get('pax')];
  const vehicle=vehicleSuggestion();
  if(vehicle)lines.push((en?'Suggested vehicle: ':'Önerilen araç: ')+vehicle);
  for(const [key,trLabel,enLabel] of [['flight','Uçuş numarası','Flight number'],['luggage','Valiz sayısı','Suitcases'],['notes','Özel istekler','Special requests']]){
   const raw=value.get(key);if(raw!==null&&String(raw).trim()!=='')lines.push((en?enLabel:trLabel)+': '+String(raw).trim());
  }
  const panel=document.querySelector('.confirmation');panel.classList.add('show');panel.querySelector('textarea').value=lines.join('\n');panel.scrollIntoView({behavior:'smooth',block:'nearest'});
 });
 document.querySelector('#copy').addEventListener('click',async()=>{const t=document.querySelector('.confirmation textarea');try{await navigator.clipboard.writeText(t.value);document.querySelector('#copystatus').textContent=en?'Copied.':'Kopyalandı.'}catch{t.focus();t.select();document.querySelector('#copystatus').textContent=en?'Select and copy the text.':'Metni seçip kopyalayabilirsiniz.'}});
}

// Scenic photo transitions and accessible, manual destination carousel.
const reduced=matchMedia('(prefers-reduced-motion: reduce)');
const slides=[...document.querySelectorAll('.hero-slide')], dots=[...document.querySelectorAll('[data-slide]')], pause=document.querySelector('.slide-pause');
if(slides.length&&pause){
 let current=0,timer=null,paused=reduced.matches,touchStart=null;
 const hero=slides[0].closest('.hero'),caption=hero.querySelector('.hero-scene-caption');
 const en=document.documentElement.lang==='en';
 function go(i){
  current=(i+slides.length)%slides.length;
  slides.forEach((s,j)=>s.classList.toggle('active',j===current));
  dots.forEach((d,j)=>d.setAttribute('aria-pressed',String(j===current)));
  if(caption)caption.textContent=slides[current].dataset.heroCaption||'';
 }
 function update(){
  clearInterval(timer);timer=null;
  hero.classList.toggle('is-paused',paused);
  pause.textContent=paused?'▶':'Ⅱ';
  pause.setAttribute('aria-label',paused?(en?'Play slideshow':'Görselleri oynat'):(en?'Pause slideshow':'Görselleri duraklat'));
  if(!paused&&!document.hidden&&!touchStart)timer=setInterval(()=>go(current+1),7000);
 }
 function manual(i){go(i);update()}
 dots.forEach((d,i)=>d.addEventListener('click',()=>manual(i)));
 hero.querySelector('.hero-prev')?.addEventListener('click',()=>manual(current-1));
 hero.querySelector('.hero-next')?.addEventListener('click',()=>manual(current+1));
 pause.addEventListener('click',()=>{paused=!paused;update()});
 hero.addEventListener('keydown',e=>{
  if(e.key==='ArrowLeft'||e.key==='ArrowRight'){e.preventDefault();manual(current+(e.key==='ArrowRight'?1:-1))}
 });
 hero.addEventListener('touchstart',e=>{
  if(e.touches.length!==1||e.target.closest('button'))return;
  touchStart={x:e.touches[0].clientX,y:e.touches[0].clientY};update();
 },{passive:true});
 hero.addEventListener('touchend',e=>{
  if(!touchStart)return;
  const start=touchStart;touchStart=null;
  const t=e.changedTouches[0];
  if(t){const dx=t.clientX-start.x,dy=t.clientY-start.y;if(Math.abs(dx)>45&&Math.abs(dx)>Math.abs(dy)*1.3){manual(current+(dx<0?1:-1));return}}
  update();
 },{passive:true});
 hero.addEventListener('touchcancel',()=>{touchStart=null;update()},{passive:true});
 document.addEventListener('visibilitychange',update);
 reduced.addEventListener('change',()=>{if(reduced.matches)paused=true;update()});
 update();
}
if(form){
 const service=form.querySelector('#service'),cards=[...document.querySelectorAll('[data-quick-service]')];
 function syncCards(){cards.forEach(a=>a.classList.toggle('active',a.dataset.quickService===service.value))}
 service.addEventListener('change',syncCards);
 cards.forEach(a=>a.addEventListener('click',e=>{
  if(e.ctrlKey||e.metaKey||e.altKey||e.shiftKey)return;
  e.preventDefault();setService(a.dataset.quickService);syncCards();
  document.querySelector('#talep').scrollIntoView({behavior:reduced.matches?'instant':'smooth',block:'start'});
  form.querySelector('#origin-choice').focus({preventScroll:true});
 }));
 syncCards();
}
const rail=document.querySelector('.dest-rail'),galleryButtons=[...document.querySelectorAll('[data-gallery]')];
if(rail){const update=()=>{galleryButtons[0].disabled=rail.scrollLeft<3;galleryButtons[1].disabled=rail.scrollLeft+rail.clientWidth>=rail.scrollWidth-3};galleryButtons.forEach(b=>b.addEventListener('click',()=>rail.scrollBy({left:Number(b.dataset.gallery)*(rail.querySelector('.destination-card').offsetWidth+15),behavior:reduced.matches?'instant':'smooth'})));rail.addEventListener('scroll',update,{passive:true});window.addEventListener('resize',update);update()}
if('IntersectionObserver' in window&&!reduced.matches){const observer=new IntersectionObserver(entries=>entries.forEach(e=>{if(e.isIntersecting){e.target.classList.add('motion-visible');observer.unobserve(e.target)}}),{threshold:.15});document.querySelectorAll('.reveal').forEach(e=>{if(e.getBoundingClientRect().top>innerHeight){e.classList.add('motion-pending');observer.observe(e)}})}

// Service map: select and filter actual named locations; no live tracking.
const coverage=document.querySelector('[data-coverage-map]');
if(coverage){
 const en=document.documentElement.lang==='en',nodes=[...coverage.querySelectorAll('[data-map-point]')],filters=[...coverage.querySelectorAll('[data-map-filter]')],details=[...coverage.querySelectorAll('[data-map-detail]')],connections=[...coverage.querySelectorAll('.map-connection')],pause=coverage.querySelector('.map-pause'),locationMenu=coverage.querySelector('#map-location');
 const groups=[...locationMenu.querySelectorAll('optgroup')].map(group=>group.cloneNode(true));
 let region='all',selected='ist',paused=reduced.matches;
 function select(key,interactive=false){
  const marker=nodes.find(n=>n.dataset.mapPoint===key);
  if(!marker||(region!=='all'&&marker.dataset.region!==region))return;
  selected=key;locationMenu.value=key;
  nodes.forEach(n=>{const active=n.dataset.mapPoint===key;n.classList.toggle('selected',active);n.setAttribute('aria-pressed',String(active))});
  details.forEach(d=>d.hidden=d.dataset.mapDetail!==key);
  connections.forEach(c=>c.classList.toggle('highlight',c.dataset.start===key||c.dataset.end===key));
  if(interactive){
   coverage.classList.add('has-active-selection');
   // Move only the selected map marker above its neighbours; preserve focus.
   if(document.activeElement!==marker)marker.parentNode.appendChild(marker);
  }
 }
 function filter(next){
  region=next;filters.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.mapFilter===next)));
  nodes.forEach(n=>{const excluded=next!=='all'&&n.dataset.region!==next;n.classList.toggle('dimmed',excluded);n.setAttribute('tabindex',excluded?'-1':'0');n.setAttribute('aria-hidden',String(excluded))});
  connections.forEach(c=>c.classList.toggle('dimmed',next!=='all'&&c.dataset.region!==next));
  locationMenu.replaceChildren(...groups.filter(g=>next==='all'||g.dataset.region===next).map(g=>g.cloneNode(true)));
  const valid=nodes.some(n=>n.dataset.mapPoint===selected&&(next==='all'||n.dataset.region===next));
  select(valid?selected:next==='ege'?'adb':'ist',true);
 }
 locationMenu.addEventListener('change',()=>select(locationMenu.value,true));
 nodes.forEach(n=>{
  n.addEventListener('click',()=>select(n.dataset.mapPoint,true));
  n.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();select(n.dataset.mapPoint,true)}});
 });
 filters.forEach(b=>b.addEventListener('click',()=>filter(b.dataset.mapFilter)));
 function updatePause(){coverage.classList.toggle('paused',paused);pause.setAttribute('aria-pressed',String(paused));pause.textContent=paused?(en?'Resume movement':'Hareketi başlat'):(en?'Pause movement':'Hareketi duraklat')}
 pause.addEventListener('click',()=>{paused=!paused;updatePause()});reduced.addEventListener('change',()=>{if(reduced.matches)paused=true;updatePause()});updatePause();select(selected);
 coverage.querySelectorAll('.map-request').forEach(a=>a.addEventListener('click',e=>{
  if(!form||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
  e.preventDefault();const url=new URL(a.href),params=url.searchParams,hasDestination=params.has('to');
  setService(params.get('service')||(params.get('mode')==='hire'?'event':'airport'));
  setLocation(hasDestination?'destination':'origin',params.get(hasDestination?'to':'from')||'');
  document.querySelector('.confirmation')?.classList.remove('show');
  document.querySelector('#talep').scrollIntoView({behavior:reduced.matches?'instant':'smooth',block:'start'});
  const target=form.querySelector(hasDestination?'#origin-choice':'#destination-choice');target.focus({preventScroll:true});
 }));
}
