(() => {
  'use strict';
  const $=(s,p=document)=>p.querySelector(s), $$=(s,p=document)=>[...p.querySelectorAll(s)];
  const geo=window.ATLAS_GEOMETRY;
  const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  const svgNS='http://www.w3.org/2000/svg';
  const num=n=>Number(n).toLocaleString('en-US');
  const el=(tag,attrs={},parent)=>{const e=document.createElementNS(svgNS,tag);for(const [k,v] of Object.entries(attrs))e.setAttribute(k,v);if(parent)parent.append(e);return e};
  const colors=['#dedcd0','#e6d8ec','#cbb0dd','#a781bd','#785394','#57366c'];
  const common={stroke:'#6d606e','stroke-width':.6,'vector-effect':'non-scaling-stroke','fill-rule':'evenodd','stroke-linejoin':'round'};
  const scale=(v,breaks)=>colors[breaks.findIndex(t=>v<=t)>=0?breaks.findIndex(t=>v<=t):5];
  const regionCounts=[0,500,1000,2000,3000];
  const regionJobs=[0,5000,15000,30000,50000];
  const muniCounts=[0,1,5,20,100];
  const colorName={spain:'Spain',europe:'Europe',catalunya:'Catalunya'};
  const atlas=$('#atlas-map'),inset=$('#canary-map');
  const countries=el('g',{'aria-hidden':'true'},atlas), regions=el('g',{},atlas), munis=el('g',{},atlas);
  const labels=el('g',{'pointer-events':'none'},atlas);
  const regionNodes=new Map(),muniNodes=new Map(),insetNodes=new Map();
  const path=(d,group,attributes={})=>el('path',{d:d.d,...common,...attributes},group);
  for(const d of geo.countries)path(d,countries,{fill:d.id==='ES'?'#b899cc':'#dfdfd1',stroke:'#a4a296','stroke-width':.65});
  for(const d of geo.regions){
    if(d.id==='ES70'){insetNodes.set(d.id,path(d,inset));continue;}
    regionNodes.set(d.id,path(d,regions));
  }
  for(const d of geo.municipalities)muniNodes.set(d.id,path(d,munis));
  inset.setAttribute('viewBox',geo.views.canary.join(' '));inset.setAttribute('preserveAspectRatio','xMidYMid meet');
  const europeUnits=$('#europe-units');
  for(let i=0;i<100;i++){let node=document.createElement('i');node.className=i<72?'purple':i<99?'lilac':'yellow';node.setAttribute('aria-hidden','true');europeUnits.append(node);}
  const config={
    europe:{loc:'Europe · CECOP network',n:'42,856',numberLabel:'cooperatives',unit:'1.3 million+ people working',focus:'europe',context:'Geographic context',caption:'CECOP, 2022–2023 snapshot, p. 5. Network totals (all three categories), not a census. Countries are shown as geographic context, not by cooperative count.',key:null,aria:'Europe, with Spain highlighted'},
    'spain-count':{loc:'Spain · worker cooperatives',n:'19,846',numberLabel:'national total',unit:'',focus:'spain',metric:'coops',context:'Autonomous communities',caption:'COCETA, 2024 activity report, p. 51. The published regional entries total 19,746 including 8 in the Central Register; the headline is 19,846. Enterprise figures are shown as printed, pending reconciliation.',key:['0','1–500','501–1,000','1,001–2,000','2,001–3,000','3,001+'],aria:'Spain, worker cooperatives by autonomous community'},
    'spain-jobs':{loc:'Spain · worker-member employment',n:'321,043',numberLabel:'direct worker-member jobs',unit:'',focus:'spain',metric:'jobs',context:'Direct worker-member jobs',caption:'COCETA, 2024 activity report, p. 52. The regional total includes 29 jobs in the non-geographic Central Register; non-member employees are not counted.',key:['0','1–5,000','5,001–15,000','15,001–30,000','30,001–50,000','50,001+'],aria:'Spain, direct worker-member employment by autonomous community'},
    catalunya:{loc:'Catalunya · cooperative register',n:'3,654',numberLabel:'worker-cooperative records',unit:'',focus:'catalunya',metric:'count',context:'Municipality of registration',caption:'Generalitat de Catalunya, register updated 8 December 2026; municipal geometry ICGC. Four worker-cooperative classes; register records, not verified distinct active enterprises. Raw counts, not population-normalized.',key:['0','1','2–5','6–20','21–100','101+'],aria:'Catalunya, registered worker-cooperative records by municipality'},
    barcelona:{loc:'Barcelona city · cooperative register',n:'928',numberLabel:'worker-cooperative records',unit:'',focus:'catalunya',metric:'count',context:'Barcelona highlighted',caption:'Generalitat de Catalunya, register updated 8 December 2026. Barcelona city (not province): 928 records; 2,726 records are registered across 450 other municipalities.',key:['Barcelona','Other municipalities with records','No records'],aria:'Catalunya, Barcelona and other municipalities highlighted'}
  };
  let activeMap='', selected='', frameId=0, view=geo.views.europe.slice(), viewTarget=view.slice();
  atlas.setAttribute('viewBox',view.join(' '));
  const mapFrame=$('.map-frame'), tip=$('#map-tip'), mapSelect=$('#map-select'), mapOutput=$('#map-selection');
  function choose(value){
    const cfg=config[activeMap]; if(!cfg || !cfg.metric) return;
    const data=cfg.focus==='spain'?geo.regions:geo.municipalities;
    const d=data.find(x=>x.id===value); selected=d?d.id:'';
    mapSelect.value=selected;
    for(const [id,e] of [...regionNodes,...muniNodes,...insetNodes]){
      if(id===selected){e.setAttribute('stroke','#241b24');e.setAttribute('stroke-width','2.2');e.setAttribute('data-selected','true');}
      else if(e.hasAttribute('data-selected')){e.setAttribute('stroke','#6d606e');e.setAttribute('stroke-width','.6');e.removeAttribute('data-selected')}
    }
    mapOutput.textContent=d?d.name+' · '+num(d[cfg.metric])+(cfg.metric==='jobs'?' jobs':cfg.metric==='coops'?' cooperatives':' records'):'';
  }
  mapSelect.addEventListener('change',()=>choose(mapSelect.value));
  function attach(node,d,group){
    node.style.cursor='pointer';
    node.addEventListener('pointermove',ev=>{
      const cfg=config[activeMap];if(!cfg || cfg.focus!==group)return;
      tip.hidden=false;tip.textContent=d.name+' · '+num(d[cfg.metric])+(cfg.metric==='jobs'?' jobs':cfg.metric==='coops'?' cooperatives':' records');
      const rect=mapFrame.getBoundingClientRect();
      tip.style.left=Math.max(5,Math.min(ev.clientX-rect.left+12,rect.width-tip.offsetWidth-5))+'px';
      tip.style.top=Math.max(5,Math.min(ev.clientY-rect.top+12,rect.height-tip.offsetHeight-5))+'px';
    });
    node.addEventListener('pointerleave',()=>tip.hidden=true);
    node.addEventListener('click',()=>choose(d.id));
    const title=el('title',{},node);title.textContent=d.name;
  }
  for(const d of geo.regions)attach((regionNodes.get(d.id)||insetNodes.get(d.id)),d,'spain');
  for(const d of geo.municipalities)attach(muniNodes.get(d.id),d,'catalunya');
  function mapText(name,lon,lat,font,opts={}){
    const x=lon*100,y=-Math.log(Math.tan(Math.PI/4+lat*Math.PI/360))*180/Math.PI*100;
    const n=el('text',{x,y,'font-size':font,'font-family':'DM, Arial, sans-serif','text-anchor':opts.anchor||'middle','font-weight':opts.weight||400,fill:opts.fill||'#28242a','paint-order':'stroke','stroke':opts.halo||'#f4f2e3','stroke-width':font*.15,'stroke-linejoin':'round','pointer-events':'none'},labels);n.textContent=name;return n;
  }
  function camera(target){
    if(target.every((v,i)=>v===viewTarget[i]))return;
    viewTarget=target.slice();cancelAnimationFrame(frameId);
    const start=view.slice(),t0=performance.now();
    function draw(t){
      const k=reduce?1:Math.min(1,(t-t0)/850);
      const eased=k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;
      // Interpolate projected center and scale exponentially for a deliberate geographic zoom.
      let w=start[2]*Math.pow(target[2]/start[2],eased),h=start[3]*Math.pow(target[3]/start[3],eased);
      const cx=(start[0]+start[2]/2)*(1-eased)+(target[0]+target[2]/2)*eased;
      const cy=(start[1]+start[3]/2)*(1-eased)+(target[1]+target[3]/2)*eased;
      view=[cx-w/2,cy-h/2,w,h];atlas.setAttribute('viewBox',view.join(' '));
      if(k<1)frameId=requestAnimationFrame(draw);
    }
    frameId=requestAnimationFrame(draw);
  }
  function renderMap(state){
    if(activeMap===state)return;activeMap=state;const cfg=config[state];tip.hidden=true;
    $('#map-location').textContent=cfg.loc;
    const mapNumber=$('#map-number');mapNumber.textContent=cfg.n;
    if(cfg.numberLabel){const label=document.createElement('span');label.className='number-label';label.textContent=' '+cfg.numberLabel;mapNumber.append(label);}
    mapNumber.parentElement.classList.toggle('europe-heading',state==='europe');
    const mapUnit=$('#map-unit');mapUnit.innerHTML=cfg.unit;mapUnit.hidden=!cfg.unit;
    $('#map-caption').textContent=cfg.caption;$('#map-context').textContent=cfg.context;atlas.setAttribute('aria-label',cfg.aria);
    $('#europe-composition').hidden=cfg.focus!=='europe';$('#canary-inset').hidden=cfg.focus!=='spain';$('#map-interaction').hidden=!cfg.metric;
    regions.style.display=cfg.focus==='spain'?'':'none';munis.style.display=cfg.focus==='catalunya'?'':'none';
    if(cfg.focus==='spain'){
      const breaks=cfg.metric==='coops'?regionCounts:regionJobs;
      for(const d of geo.regions){
        const node=regionNodes.get(d.id)||insetNodes.get(d.id);
        node.setAttribute('fill',scale(d[cfg.metric],breaks));
        node.setAttribute('stroke',d.id==='ES51'?'#50375e':'#786879');
        node.setAttribute('stroke-width',d.id==='ES51'?'1.4':'.7');
      }
    }
    if(cfg.focus==='catalunya'){
      for(const d of geo.municipalities){const n=muniNodes.get(d.id);n.setAttribute('fill',state==='barcelona'?(d.id==='080193'?'#624079':d.count>0?'#cbb0dd':'#dfdfd1'):scale(d.count,muniCounts));n.setAttribute('stroke-width',state==='barcelona'&&d.id==='080193'?'2':'.45');n.setAttribute('stroke','#827589')}
    }
    labels.replaceChildren();
    if(cfg.focus==='europe'){mapText('Spain',-4,40.4,115,{weight:700,fill:'#4c305b'});mapText('EUROPE',13,55,140,{fill:'#6e6a60'});}
    if(cfg.focus==='spain'){
      mapText('Andalucía',-4.7,37.4,35,{weight:700});mapText('Catalunya',1.6,42.05,35,{weight:700});mapText('País Vasco',-2.6,43.35,24,{weight:700});mapText('Valencia',-.7,39.6,29,{weight:700});mapText('Madrid',-3.65,40.65,25);
    }
    if(cfg.focus==='catalunya'){
      mapText('Lleida',.63,41.58,9,{weight:700});mapText('Girona',2.82,42.02,9,{weight:700});mapText('Tarragona',1.27,41.10,9,{weight:700});mapText('Barcelona',2.22,41.36,state==='barcelona'?14:11,{anchor:'start',weight:700,fill:'#523363'});
      const bx=2.17*100,by=-Math.log(Math.tan(Math.PI/4+41.39*Math.PI/360))*180/Math.PI*100;
      el('circle',{cx:bx,cy:by,r:state==='barcelona'?3.5:2.4,fill:'#f5d565',stroke:'#533469','stroke-width':1.2,'vector-effect':'non-scaling-stroke'},labels);
    }
    const key=$('#map-key');key.replaceChildren();key.hidden=!cfg.key;
    if(cfg.key){cfg.key.forEach((label,i)=>{const r=document.createElement('div');r.className='legend-row';const sw=document.createElement('i');sw.className='swatch';sw.style.background=state==='barcelona'?['#624079','#cbb0dd','#dfdfd1'][i]:colors[i];r.append(sw,document.createTextNode(label));key.append(r);});}
    if(cfg.metric){
      const data=(cfg.focus==='spain'?geo.regions:geo.municipalities).slice().sort((a,b)=>a.name.localeCompare(b.name));
      mapSelect.replaceChildren(new Option('Select '+(cfg.focus==='spain'?'a region':'a municipality'),''));
      for(const d of data)mapSelect.add(new Option(d.name,d.id));
      $('#map-select-label').textContent=cfg.focus==='spain'?'Explore regions':'Explore municipalities';
      choose(state==='barcelona'?'080193':'');
    }
    camera(geo.views[cfg.focus]);
  }

  const waffle=$('#waffle'),ctx=waffle.getContext('2d');
  let waffleState='all';
  let waffleVisible=0,waffleActivated=false,waffleFrame=0;
  const waffleTargets={all:928,province:2701,'other-provinces':3654};
  const waffleGroups=[
    {end:928,color:'#67447b'},
    {end:2701,color:'#68859b'},
    {end:3654,color:'#ae8c43'}
  ];
  function paintWaffle(){
    const box=waffle.parentElement.getBoundingClientRect();if(box.width<1 || box.height<1)return;
    const dpr=Math.min(2,devicePixelRatio||1),w=box.width,h=box.height;
    waffle.width=Math.round(w*dpr);waffle.height=Math.round(h*dpr);ctx.setTransform(dpr,0,0,dpr,0,0);
    ctx.clearRect(0,0,w,h);
    const total=3654,cols=Math.ceil(Math.sqrt(total*w/h)),rows=Math.ceil(total/cols);
    let pitch=Math.min((w-12)/cols,(h-12)/rows);const cell=Math.max(.4,pitch*.79);
    const left=(w-cols*pitch)/2,top=(h-rows*pitch)/2;
    for(let i=0;i<total;i++){
      const group=waffleGroups.find(g=>i<g.end);
      ctx.fillStyle=i<waffleVisible?group.color:'#d8d4c8';
      ctx.fillRect(left+(i%cols)*pitch,top+Math.floor(i/cols)*pitch,cell,cell);
    }
  }
  function animateWaffle(target){
    cancelAnimationFrame(waffleFrame);
    if(reduce){waffleVisible=target;paintWaffle();return;}
    const start=waffleVisible,t0=performance.now();
    const duration=Math.min(1100,600+Math.abs(target-start)*.2);
    function frame(now){
      const p=Math.min(1,(now-t0)/duration);
      waffleVisible=start+(target-start)*(1-(1-p)*(1-p));
      paintWaffle();
      if(p<1)waffleFrame=requestAnimationFrame(frame);
      else{waffleVisible=target;waffleFrame=0;}
    }
    waffleFrame=requestAnimationFrame(frame);
  }
  function resetWaffle(){
    if(!waffleActivated&&waffleVisible===0)return;
    waffleActivated=false;cancelAnimationFrame(waffleFrame);waffleFrame=0;
    waffleVisible=0;paintWaffle();
  }
  function activateWaffle(){
    if(waffleActivated)return;
    waffleActivated=true;animateWaffle(waffleTargets[waffleState]);
  }
  function renderWaffle(state){
    waffleState=state;
    const views={
      all:['3,654','worker-cooperative records','928 of 3,654 worker-cooperative register records in Barcelona city are colored purple'],
      province:['1,773','records in the rest of Barcelona province','Barcelona city records are purple; 1,773 records elsewhere in Barcelona province are blue'],
      'other-provinces':['953','records in the rest of Catalunya','928 Barcelona city records are purple, 1,773 elsewhere in Barcelona province are blue, and 953 in Girona, Lleida and Tarragona provinces are gold']
    };
    const view=views[state];
    $('#waffle-number').textContent=view[0];$('#waffle-unit').textContent=view[1];
    waffle.setAttribute('aria-label',view[2]);
    waffle.closest('.waffle-stage').dataset.state=state;
    if(waffleActivated)animateWaffle(waffleTargets[state]);else paintWaffle();
  }
  if(window.ResizeObserver)new ResizeObserver(paintWaffle).observe(waffle.parentElement);
  const coll=$('#collage'),courier=$('.courier-picture');
  function renderCollage(state){coll.dataset.state=state;}
  function renderCourier(state){courier.dataset.state=state;$('.callout.comm span').textContent=state==='control'?'Worker monitoring':'Communication';$('.callout.order span').textContent=state==='control'?'Performance evaluation':'Incoming orders';$('.callout.route span').textContent=state==='control'?'Access to future work':'Delivery routes';}
  let revealedCourierState='',courierRevealFrame=0;
  function hideCourierCallouts(){
    if(!revealedCourierState)return;
    revealedCourierState='';cancelAnimationFrame(courierRevealFrame);
    courier.removeAttribute('data-revealed');
  }
  function revealCourierCallouts(state){
    if(revealedCourierState===state)return;
    revealedCourierState=state;cancelAnimationFrame(courierRevealFrame);
    courier.removeAttribute('data-revealed');
    if(reduce){courier.setAttribute('data-revealed','');return;}
    courierRevealFrame=requestAnimationFrame(()=>{
      courierRevealFrame=requestAnimationFrame(()=>courier.setAttribute('data-revealed',''));
    });
  }
  // The city map is a context map (not a fabricated local cooperative distribution).
  const city=$('#city-map');city.setAttribute('viewBox',geo.views.barcelona.join(' '));city.setAttribute('preserveAspectRatio','xMidYMid meet');
  const defs=el('defs',{},city);const clip=el('clipPath',{id:'city-land'},defs);const land=el('g',{},city);
  for(const n of geo.neighborhoods){
    el('path',{d:n.d,'fill-rule':'evenodd'},clip);
    const f=['#d5b4e3','#c8a9da','#d9bfea','#bb98d0','#d9c9e1','#c4a7d7','#d8c2e1','#e0cde7','#c9afd9','#d1b6de'][Math.max(0,Number(n.district)-1)%10];
    path(n,land,{fill:f,stroke:'#685870','stroke-width':.9});
  }
  const street=el('g',{'clip-path':'url(#city-land)','pointer-events':'none'},city);
  for(const type of ['minor','major'])el('path',{d:window.ATLAS_STREETS[type],fill:'none',stroke:type==='major'?'#faf6db':'#eee6cd','stroke-width':type==='major'?1.2:.5,'vector-effect':'non-scaling-stroke','stroke-linecap':'round',opacity:type==='major'?1:.85},street);
  const outlines=el('g',{'pointer-events':'none'},city);for(const n of geo.neighborhoods)path(n,outlines,{fill:'none',stroke:'#746582','stroke-width':.65,opacity:.75});
  const cityLabels=el('g',{},city);
  const matching=['sant antoni','sants','sarrià','la vila de gràcia','sant andreu','el poblenou','la dreta de l\'eixample','el barri gòtic'];
  for(const n of geo.neighborhoods){
    const key=n.name.toLowerCase();if(!matching.includes(key))continue;
    const name=({'la vila de gràcia':'Gràcia','el poblenou':'Poblenou',"la dreta de l'eixample":'Eixample','el barri gòtic':'Barri Gòtic'})[key]||n.name;
    const x=n.center[0]+(key==='el barri gòtic'?.15:0);
    const y=n.center[1]+(key==='sant antoni'?.32:key==='sants'?.35:key==='el barri gòtic'?-.38:0);
    const e=el('text',{x,y,'font-size':.43,'font-family':'DM, Arial','font-weight':700,'text-anchor':'middle',fill:'#2f2834','paint-order':'stroke',stroke:'#f4f2e3','stroke-width':.10},cityLabels);e.textContent=name;
  }
  const stories=$$('[data-story]').map(root=>({root,steps:$$('.step',root),state:null,fn:{geography:renderMap,waffle:renderWaffle,collage:renderCollage,courier:renderCourier}[root.dataset.story]}));
  const chapters=$$('main > .chapter, #sources');let pending=false;
  function update(){
    pending=false;const wh=window.innerHeight, mobile=innerWidth<=650, target=wh*(mobile?.79:.54);
    for(const story of stories){
      const rect=story.root.getBoundingClientRect();
      if(rect.bottom<0||rect.top>wh){
        if(story.root.dataset.story==='courier')hideCourierCallouts();
        if(story.root.dataset.story==='waffle'&&rect.top>wh)resetWaffle();
        if(story.root.dataset.story==='collage'&&rect.top>wh)coll.removeAttribute('data-revealed');
        continue;
      }
      let current=story.steps[0];for(const step of story.steps){if(step.getBoundingClientRect().top<=target)current=step;}
      const state=current.dataset.scene;if(state!==story.state){story.state=state;for(const step of story.steps)step.classList.toggle('is-active',step===current);story.fn(state);}
      if(story.root.dataset.story==='waffle'){
        if(current.getBoundingClientRect().top<=target)activateWaffle();
        else resetWaffle();
      }
      if(story.root.dataset.story==='collage'){
        coll.toggleAttribute('data-revealed',current.getBoundingClientRect().top<=target);
      }
      if(story.root.dataset.story==='courier'){
        if(current.getBoundingClientRect().top<=target)revealCourierCallouts(state);
        else hideCourierCallouts();
      }
    }
    const limit=document.documentElement.scrollHeight-wh;$('.progress').style.transform='scaleX('+Math.max(0,Math.min(1,scrollY/Math.max(1,limit)))+')';
    let active='';for(const chapter of chapters){if(chapter.getBoundingClientRect().top<=wh*.4)active=chapter.id;}
    for(const a of $$('.masthead nav a')){if(a.hash==='#'+active)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current');}
  }
  function schedule(){if(!pending){pending=true;requestAnimationFrame(update)}}
  addEventListener('scroll',schedule,{passive:true});addEventListener('resize',()=>{schedule();paintWaffle()});
  // Initialize scene labels and geometry; waffle colors activate with the scroll steps.
  for(const story of stories){const first=story.steps[0];story.state=first.dataset.scene;first.classList.add('is-active');story.fn(story.state);}
  schedule();
})();
