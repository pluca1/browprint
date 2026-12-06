const $$=v=>'$'+(Math.round(v*100)/100).toFixed(v%1?2:0);
const STEN={why:['Joined pair: neither side can slide, and both sit level','Skin-safe adhesive grips while you fill, then peels off clean','Wide border holds on skin, not brow hairs','See-through film with a printed mm guide','Peel tabs and a nose notch for dead-centre placement'],
  use:['Wipe your brow area with a prep wipe and let it dry','Line the nose notch up with the bridge of your nose','Press from the centre out to the peel tabs','Fill in with pencil or powder, then peel from a tab']};
const P={
 s10:{g:'sten',n:'Try pack',t:'10 one-piece pairs',p:19,img:'s10',blurb:'Your design, 10 pairs. A good first box.',why:STEN.why,box:['10 one-piece stencil pairs cut to your design','How-to card'],use:STEN.use},
 s30:{g:'sten',n:'Month pack',t:'30 one-piece pairs',p:39,was:57,img:'s30',badge:'Best value',blurb:'$1.30 a pair instead of $1.90.',why:['Best price per pair: $1.30 instead of $1.90',...STEN.why],box:['30 one-piece stencil pairs cut to your design','How-to card'],use:STEN.use},
 club:{g:'sten',n:'Refill club',t:'30 pairs every 2 months',p:33,was:39,img:'club',badge:'Save 15%',club:1,blurb:'Never run out. Free shipping, skip or cancel any time.',why:['15% off the Month pack price, every delivery','Free shipping on every delivery','Re-scan any time and your next box is cut to your new design','Skip, pause or cancel in one tap',...STEN.why.slice(0,2)],box:['30 one-piece stencil pairs every 2 months'],use:STEN.use},
 tint:{g:'extra',n:'Brow tint',t:'At-home tint kit',p:24,img:'tint',shade:1,blurb:'Tints the hairs, lasts up to 4 weeks.',why:['Shade matched to the brow colour in your photo','Tints the hairs themselves, so brows look fuller without makeup','Lasts up to 4 weeks','Use it through your stencil for a perfectly shaped tint'],box:['Tint and developer','Mixing dish and brush','Instructions'],use:['Do a patch test 48 hours before first use','Stick on your stencil, mix and apply','Leave for the time on the pack, then wipe off and peel']},
 pencil:{g:'extra',n:'Brow pencil',t:'Fine-tip pencil with spoolie',p:16,img:'pencil',shade:1,blurb:'Ultra-fine tip draws hair-like strokes.',why:['Shade matched to the brow colour in your photo','1.5 mm tip for hair-like strokes inside the stencil line','Long-wear, smudge-resistant formula','Spoolie on the end to blend and brush through'],box:['1 retractable brow pencil with spoolie'],use:['Fill inside the stencil with short, upward strokes','Peel the stencil off','Brush through with the spoolie to soften']},
 powder:{g:'extra',n:'Brow powder',t:'Compact with angled brush',p:18,img:'powder',shade:1,blurb:'Soft, buildable fill, perfect through a stencil.',why:['Shade matched to the brow colour in your photo','Soft, buildable powder for a natural, fuller fill','Presses cleanly through the stencil for a crisp edge','Mirror compact with an angled brush'],box:['Brow powder compact with mirror','Angled brush'],use:['Tap the brush and press powder through the stencil','Build up the tail more than the head','Peel off and blend the front edge with a spoolie']},
 gel:{g:'extra',n:'Clear brow gel',t:'Flexible hold',p:15,img:'gel',blurb:'Locks hairs in place all day, no flakes.',why:['Clear, so it works with any shade','Flexible hold that sets hairs without going crunchy','Doesn’t flake or leave white residue','Seals pencil and powder so it lasts longer'],box:['1 clear brow gel with fine wand'],use:['After peeling the stencil, brush hairs up and out','Let it set for 30 seconds']},
 wipes:{g:'extra',n:'Prep wipes',t:'30 wipes, resealable pack',p:9,img:'wipes',blurb:'Removes oil so your stencil grips. Tidies edges after.',why:['Removes oil and moisturiser, the main reason stencils slip','Alcohol-free, gentle on the brow area','Handy for cleaning up any edges after you peel'],box:['30 wipes in a resealable pack'],use:['Wipe your brow area and let it dry before applying','Use a fresh corner to tidy edges after']},
 tweezers:{g:'extra',n:'Slanted tweezers',t:'Stainless steel precision tips',p:14,img:'tweezers',blurb:'Your stencil shows exactly which hairs to remove.',why:['Precision-ground slanted tips grip even short, fine hairs','Stainless steel, easy to clean','With the stencil on, any hair outside the line is a stray: pluck it and your shape stays crisp'],box:['1 pair of slanted tweezers','Protective tip cap'],use:['Stick on your stencil','Pluck hairs outside the stencil, in the direction of growth']},
 kStart:{g:'kit',n:'Starter kit',t:'Try pack, brow pencil, prep wipes',p:37,items:['s10','pencil','wipes'],badge:'Save $7',img:'kStart',blurb:'Everything to get started.'},
 kDay:{g:'kit',n:'Everyday kit',t:'Month pack, pencil, powder, gel, wipes',p:79,items:['s30','pencil','powder','gel','wipes'],badge:'Save $18',img:'kDay',blurb:'A month of perfect brows.'},
 kPro:{g:'kit',n:'Complete kit',t:'Month pack, tint, pencil, powder, gel, wipes, tweezers',p:108,items:['s30','tint','pencil','powder','gel','wipes','tweezers'],badge:'Save 20%',img:'kPro',blurb:'The full brow routine in one box.'}};
for(const k in P){const x=P[k];if(x.items){x.was=x.items.reduce((t,i)=>t+P[i].p,0);x.why=['Saves '+$$(x.was-x.p)+' on buying each item separately',...x.items.map(i=>P[i].n+': '+P[i].blurb)];x.box=x.items.map(i=>P[i].n+(P[i].shade?' (matched shade)':'')+', '+P[i].t.toLowerCase());x.use=STEN.use}}
const Q={};for(const k in P)Q[k]=0;
const shadeRGB=()=>`rgb(${S.cols[S.col][1].join(',')})`;

/* ---------- product pictures (drawn, so they always match the customer's design and shade) ---------- */
function stencilArt(n,dx,dy,sc){
  if(!S.pts)return '';
  const B=brows(),L=(B.A.L+B.B.L)/2,ua=(B.A.ua+B.B.ua)/2,o=outlineMM(SHAPES[S.shape],ua,L,S.adj,32),half=B.gap/2,K=PIECE;
  let top=0;o.hi.forEach(p=>top=Math.max(top,p[1]));
  const W=2*(half+L+K.side+K.tab),k=sc*130/W,cx0=80+dx,cy0=62+dy+(top+K.top-K.bot)*k/2,tx=v=>cx0+v*k,ty=v=>cy0+v*k;
  let g='';
  for(let i=n-1;i>=0;i--){const ox=i*5,oy=-i*5,op=i?.55:1;
    g+=`<g transform="translate(${ox} ${oy})" opacity="${op}"><path d="${piecePath(half,L,top,tx,ty)}" fill="#fff" fill-opacity=".9" stroke="#c9aaa0" stroke-width=".8"/>`;
    if(!i)for(const sg of [-1,1])g+=`<path d="${pathFrom(o,v=>cx0+sg*(half+v)*k,v=>cy0-v*k)}" fill="${shadeRGB()}" fill-opacity=".18" stroke="#c93d5a" stroke-width="1"/>`;
    g+='</g>'}
  return g;
}
const ART={
 pencil:c=>`<g transform="rotate(-28 80 60)"><rect x="22" y="53" width="96" height="14" rx="3" fill="#2a1c16"/><rect x="100" y="53" width="8" height="14" fill="#c9a24c"/><path d="M118 53l18 7-18 7z" fill="#e9c6b4"/><path d="M130 57.6l6 2.4-6 2.4z" fill="${c}"/><rect x="8" y="55" width="14" height="10" rx="2" fill="#c9a24c"/><g stroke="#2a1c16" stroke-width="1.6">${[0,1,2,3,4,5].map(i=>`<path d="M${-14+i*3.5} 53v14"/>`).join('')}</g><rect x="-16" y="59" width="24" height="2" fill="#2a1c16"/><text x="40" y="63.5" font-family="Outfit,sans-serif" font-size="7" font-weight="700" fill="#f3dcd4">BROW FIT</text></g>`,
 powder:c=>`<ellipse cx="80" cy="96" rx="52" ry="9" fill="#000" opacity=".08"/><circle cx="80" cy="66" r="40" fill="#2a1c16"/><circle cx="80" cy="66" r="31" fill="${c}"/><path d="M58 48q22-14 44 0" stroke="#fff" stroke-opacity=".25" stroke-width="5" fill="none"/><rect x="112" y="20" width="10" height="64" rx="3" transform="rotate(35 117 52)" fill="#c9a24c"/><path d="M128 6l14 10-8 8-12-6z" transform="rotate(5 132 14)" fill="#2a1c16"/>`,
 tint:c=>`<rect x="34" y="24" width="62" height="76" rx="6" fill="#fff" stroke="#d9c3bb"/><rect x="34" y="24" width="62" height="18" rx="6" fill="#2a1c16"/><text x="65" y="37" text-anchor="middle" font-family="Outfit,sans-serif" font-size="8" font-weight="700" fill="#f3dcd4">BROW TINT</text><circle cx="65" cy="70" r="16" fill="${c}"/><rect x="104" y="44" width="20" height="54" rx="5" fill="#f6ece7" stroke="#d9c3bb"/><rect x="106" y="34" width="16" height="12" rx="3" fill="#2a1c16"/><rect x="107" y="62" width="14" height="18" rx="2" fill="${c}"/>`,
 gel:c=>`<rect x="66" y="40" width="28" height="68" rx="9" fill="#e8f1f4" stroke="#b9ccd3"/><rect x="66" y="40" width="28" height="68" rx="9" fill="url(#gl)"/><rect x="69" y="12" width="22" height="30" rx="4" fill="#2a1c16"/><text x="80" y="80" text-anchor="middle" font-family="Outfit,sans-serif" font-size="7" font-weight="700" fill="#2a1c16" transform="rotate(-90 80 78)">CLEAR GEL</text><defs><linearGradient id="gl"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset=".4" stop-color="#fff" stop-opacity="0"/></linearGradient></defs><rect x="104" y="30" width="4" height="62" rx="2" fill="#2a1c16" transform="rotate(20 106 60)"/><rect x="113" y="18" width="9" height="18" rx="4" fill="#5a4a42" transform="rotate(20 117 27)"/>`,
 wipes:c=>`<rect x="26" y="34" width="108" height="66" rx="16" fill="#fff" stroke="#d9c3bb"/><path d="M48 34h64v22q-32 14-64 0z" fill="#c93d5a"/><text x="80" y="80" text-anchor="middle" font-family="Outfit,sans-serif" font-size="11" font-weight="700" fill="#2a1c16">PREP WIPES</text><text x="80" y="92" text-anchor="middle" font-family="Outfit,sans-serif" font-size="8" fill="#6e5a50">30 · alcohol-free</text><path d="M62 30q18-20 38 0" fill="#fff" stroke="#d9c3bb"/>`,
 tweezers:c=>`<g transform="rotate(-35 80 62)"><path d="M18 58l104-6 14 7-14 3-104-2z" fill="#9aa3ab"/><path d="M18 62l104 2 14-2-14 8-104-6z" fill="#7d868f"/><rect x="34" y="55" width="46" height="12" rx="3" fill="#c93d5a" opacity=".85"/></g>`};
function art(id){
  const c=shadeRGB(),wrap=x=>`<svg viewBox="0 0 160 120" aria-hidden="true">${x}</svg>`;
  if(id==='s10')return wrap(stencilArt(2,-3,4,1));
  if(id==='s30')return wrap(stencilArt(3,-6,8,1)+`<text x="146" y="110" text-anchor="end" font-family="Outfit,sans-serif" font-size="16" font-weight="700" fill="#2a1c16">×30</text>`);
  if(id==='club')return wrap(stencilArt(2,-3,4,.9)+`<g fill="none" stroke="#c93d5a" stroke-width="3" stroke-linecap="round"><path d="M118 98a16 16 0 1 0-6 12"/><path d="M110 104l3 6 6-2"/></g><text x="22" y="110" font-family="Outfit,sans-serif" font-size="11" font-weight="700" fill="#2a1c16">every 2 months</text>`);
  if(P[id].items){const its=P[id].items,n=its.length,cols=n>4?4:n,rows=Math.ceil(n/cols),sc=Math.min(.9/cols*1.6,.6);
    return wrap(its.map((it,i)=>{const cx=(i%cols+.5)*160/cols,cy=(Math.floor(i/cols)+.5)*120/rows,inner=it[0]==='s'?stencilArt(1,0,0,1):ART[it](c);
      return `<g transform="translate(${cx-80*sc} ${cy-60*sc}) scale(${sc})">${inner}</g>`}).join(''))}
  return wrap(ART[id](c));
}

/* ---------- cards, cart, details ---------- */
function card(id){const x=P[id];
  return `<article class="pc" id="pc-${id}"><button class="pimg" data-d="${id}" aria-label="See details: ${x.n}">${x.badge?`<span class="badge">${x.badge}</span>`:''}<span class="art" data-art="${id}"></span></button>
  <div class="pb"><h4><a href="#${id}" data-d="${id}">${x.n}</a></h4><p>${x.t}${x.shade?' · <i class="shd"></i>':''}</p><p>${x.blurb}</p><a href="#${id}" class="more" data-d="${id}">Why it’s better ›</a>
  <div class="pf"><span class="pr">${$$(x.p)}${x.was?`<s>${$$(x.was)}</s>`:''}</span><span class="ctl" data-c="${id}"></span></div></div></article>`}
$('c-kits').innerHTML=['kStart','kDay','kPro'].map(card).join('');
$('c-sten').innerHTML=['s10','s30','club'].map(card).join('');
$('c-extra').innerHTML=['tint','pencil','powder','gel','wipes','tweezers'].map(card).join('');
function ctl(id){const x=P[id],q=Q[id];
  if(x.club)return `<button class="add${q?' joined':''}" data-a="${id}" aria-pressed="${!!q}">${q?'Joined ✓':'Join'}</button>`;
  return q?`<span class="step" data-k="${id}"><button aria-label="Remove one ${x.n}">−</button><output>${q}</output><button aria-label="Add one ${x.n}">+</button></span>`:`<button class="add" data-a="${id}">Add</button>`}
function arts(){document.querySelectorAll('[data-art]').forEach(e=>e.innerHTML=art(e.dataset.art))}
function cart(){
  const shade=S.cols[S.col][0];
  document.querySelectorAll('.shd').forEach(e=>e.textContent='matched: '+shade);
  $('shadenote').textContent='Tint, pencil and powder come in your matched shade: '+shade+'.';
  document.querySelectorAll('[data-c]').forEach(e=>{const id=e.dataset.c;e.innerHTML=ctl(id);$('pc-'+id).classList.toggle('on',Q[id]>0)});
  let tot=0;for(const k in P)tot+=P[k].p*Q[k];
  $('otot').textContent=$$(tot);
  const n=Object.values(Q).reduce((a,b)=>a+b,0);
  $('orep').textContent=!n?'Your cart is empty':Q.club?`today, then ${$$(P.club.p)} every 2 months`:n+' item'+(n>1?'s':'')+' · free shipping over $50';
  $('order').disabled=!n;
  if(!$('osum').hidden)orderSum();
  if(!$('pd').hidden&&$('pd').open)detail($('pd').dataset.id,true);
}
document.addEventListener('click',e=>{
  const st=e.target.closest('.step button');
  if(st){const k=st.parentElement.dataset.k,up=st===st.parentElement.lastElementChild;Q[k]=clamp(Q[k]+(up?1:-1),0,9);cart();return}
  const ad=e.target.closest('[data-a]');
  if(ad){const id=ad.dataset.a;Q[id]=P[id].club?(Q[id]?0:1):1;cart();return}
  const d=e.target.closest('[data-d]');
  if(d){e.preventDefault();detail(d.dataset.d)}
});
function detail(id,refresh){
  const x=P[id],dl=$('pd');dl.dataset.id=id;
  $('pdin').innerHTML=`<div style="position:relative"><div class="pimg">${x.badge?`<span class="badge">${x.badge}</span>`:''}${art(id)}</div><button class="x" id="pdx" aria-label="Close">×</button></div>
  <div class="in"><h3>${x.n}</h3><p class="tag2">${x.t}${x.shade?' · matched: '+S.cols[S.col][0]:''}</p>
  <div class="pf" style="margin:0 0 6px"><span class="pr">${$$(x.p)}${x.was?`<s>${$$(x.was)}</s>`:''}${x.club?' <span class="muted" style="font-weight:400">every 2 months</span>':''}</span><span class="ctl">${ctl(id)}</span></div>
  <h5>Why it’s better</h5><ul>${x.why.map(w=>`<li>${w}</li>`).join('')}</ul>
  <h5>In the box</h5><ul>${x.box.map(w=>`<li>${w}</li>`).join('')}</ul>
  <h5>How to use</h5><ul>${x.use.map(w=>`<li>${w}</li>`).join('')}</ul></div>`;
  $('pdx').onclick=()=>dl.close?dl.close():dl.removeAttribute('open');
  if(!refresh){if(dl.showModal)dl.showModal();else dl.setAttribute('open','')}
}
$('pd').addEventListener('click',e=>{if(e.target===$('pd'))$('pd').close()});
function orderSum(){
  const B=brows(),f=v=>v.toFixed(1)+' mm',sh=SHAPES[S.shape],c=S.cols[S.col];
  const ref='BF-'+sh.n.replace(/[^A-Za-z]/g,'').slice(0,3).toUpperCase()+'-'+Math.round((B.A.L+B.B.L)/2*10)+'-'+Math.round((B.A.H+B.B.H)/2*10)+'-'+Math.round(B.gap*10);
  const lines=Object.keys(P).filter(k=>Q[k]).map(k=>[P[k].n,P[k].club?$$(P[k].p)+' every 2 months':Q[k]+' × '+$$(P[k].p)]);
  $('odl').innerHTML=[['Shape',sh.n],['Length',f((B.A.L+B.B.L)/2)],['Height at arch',f((B.A.H+B.B.H)/2)],['Gap between brows',f(B.gap)],['Shade',c[0]],...lines,['Total today',$('otot').textContent],['Design ref',ref]].map(x=>`<dt>${x[0]}</dt><dd>${x[1]}</dd>`).join('');
}
$('order').onclick=()=>{orderSum();$('osum').hidden=false;$('osum').scrollIntoView({behavior:'smooth',block:'nearest'})};
$('toshop').onclick=()=>{arts();$('shop').scrollIntoView({behavior:'smooth'})};
new IntersectionObserver(es=>{if(es.some(e=>e.isIntersecting))arts()}).observe($('shop'));
window.bfCart=()=>{cart();if(S.pts)arts()};cart();
