{
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const BASE=document.body.dataset.base||'';
const LOGO=BASE+'img/logo-main-color.webp', SMALL=BASE+'img/logo-small-color.webp', LINE=BASE+'img/logo-small-line.webp';
const toast=t=>{const e=$('#toast');e.textContent=t;e.classList.add('on');clearTimeout(e._t);e._t=setTimeout(()=>e.classList.remove('on'),1600)};
const copy=t=>{try{navigator.clipboard.writeText(t).then(()=>toast('Скопійовано'),()=>toast('Не вдалося скопіювати'))}catch(e){toast('Не вдалося скопіювати')}};

/* ---------- навігація сайту ---------- */
const nav=$('.site-nav'),bt=$('.site-nav__burger');
bt&&bt.addEventListener('click',()=>{const o=nav.classList.toggle('site-nav--open');bt.setAttribute('aria-expanded',o)});
const closeItems=ex=>$$('.site-nav__item--open').forEach(x=>{if(x===ex)return;x.classList.remove('site-nav__item--open');$('.site-nav__caret',x).setAttribute('aria-expanded','false')});
$$('.site-nav__caret').forEach(b=>b.addEventListener('click',()=>{const li=b.parentElement,o=!li.classList.contains('site-nav__item--open');closeItems(li);li.classList.toggle('site-nav__item--open',o);b.setAttribute('aria-expanded',o)}));
document.addEventListener('click',e=>{if(!e.target.closest('.site-nav__item'))closeItems();if(nav&&!e.target.closest('.site-nav')&&nav.classList.contains('site-nav--open')){nav.classList.remove('site-nav--open');bt.setAttribute('aria-expanded','false')}});
$$('.sn__t').forEach(b=>b.addEventListener('click',()=>{const ul=b.closest('li').querySelector('ul');const o=ul.hidden;ul.hidden=!o;b.setAttribute('aria-expanded',o);b.textContent=o?'–':'+'}));
const st=$('.nav-menu__toggle');st&&st.addEventListener('click',()=>{const o=st.closest('.side').classList.toggle('is-open');st.setAttribute('aria-expanded',o)});
const tt=$('#toTop');if(tt){const f=()=>tt.classList.toggle('to-top--visible',scrollY>600);addEventListener('scroll',f,{passive:true});f();tt.addEventListener('click',()=>{scrollTo({top:0,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});$('#main').focus({preventScroll:true})})}
addEventListener('keydown',e=>{if(e.key==='Escape'){if(nav&&nav.classList.contains('site-nav--open')){nav.classList.remove('site-nav--open');bt.setAttribute('aria-expanded','false');bt.focus()}closeItems();closeLb&&closeLb();$('#qres').hidden=true}});
document.addEventListener('submit',e=>{if(e.target.closest('.demo'))e.preventDefault()});
document.addEventListener('change',e=>{const b=e.target.closest('.hb-checklist__box');if(b)b.closest('li').classList.toggle('is-done',b.checked)});
/* ---------- пошук ---------- */
const q=$('#q'),qr=$('#qres');
q&&q.addEventListener('input',()=>{const v=q.value.trim().toLowerCase();if(!v){qr.hidden=true;return}
 const r=(window.KSU_PAGES||[]).filter(p=>(p.t+' '+p.d+' '+p.g).toLowerCase().includes(v)).slice(0,10);
 qr.innerHTML=r.length?r.map(p=>`<li><a href="${BASE}${p.u}">${esc(p.t)}<small>${esc(p.g?p.g+' · ':'')}${esc(p.d)}</small></a></li>`).join(''):'<li class="none">Нічого не знайдено. Спробуйте «логотип», «меню» або «футер».</li>';qr.hidden=false});
document.addEventListener('click',e=>{if(qr&&!e.target.closest('.search'))qr.hidden=true});
let closeLb=()=>{};
/* ---------- код, номери ---------- */
{

document.addEventListener('click',e=>{
  const b=e.target.closest('[data-code]');if(b){const d=b.closest('.demo');const on=d.classList.toggle('code');b.setAttribute('aria-pressed',on);b.textContent=on?'Сховати код':'Код'}
  const n=e.target.closest('[data-num]');if(n){const m=$('#'+n.dataset.num);const on=m.classList.toggle('show-n');n.setAttribute('aria-pressed',on)}
  const c=e.target.closest('.copy');if(c)copy(c.parentElement.querySelector('code').textContent);
});
$$('pre').forEach(p=>{const w=p.parentElement;if(!w.classList.contains('codewrap')&&!w.classList.contains('demo__code'))return;w.style.position='relative';w.insertAdjacentHTML('beforeend','<button class="btn-mini copy" type="button">Копіювати</button>')});
$$('[data-code]').forEach(b=>b.setAttribute('aria-pressed','false'));


}
/* ---------- малий логотип: розміри ---------- */
if($('#smallSizes')){

$('#smallSizes').innerHTML=[50,40,30,25,20].map(mm=>`<figure style="margin:0;text-align:center"><img src="${SMALL}" alt="" style="width:${mm*3}px;display:block;margin:auto"><figcaption style="font-size:13px;margin-top:6px;font-weight:600;color:${mm<25?'var(--error)':'inherit'}">${mm} мм${mm<25?' · менше мінімуму':mm===25?' · мінімум':''}</figcaption></figure>`).join('');


}
/* ---------- тест фону ---------- */
if($('#bgBtns')){

const BG=[
 {n:'Білий',bg:'#fff',v:'color',ok:'ok',t:'Кольоровий логотип. Основна версія.'},
 {n:'Світло-блакитний',bg:'var(--brand-ice)',v:'color',ok:'ok',t:'Кольоровий логотип або чорний лінійний. Фон світлий і спокійний.'},
 {n:'Академічна синь',bg:'var(--brand-academic)',v:'white',ok:'ok',t:'Білий прозорий лінійний логотип (брендбук: «на будь-якому темнішому фоні»).'},
 {n:'Темно-синій',bg:'var(--brand-navy)',v:'underlay',ok:'ok',t:'Кольоровий логотип на білій круглій підкладці або білий лінійний.'},
 {n:'Бурштин (CTA)',bg:'var(--cta)',v:'black',ok:'warn',t:'Тільки чорний лінійний. Краще не ставити логотип на бурштин: це колір кнопок, а не бренду.'},
 {n:'Фото з затемненням',bg:'linear-gradient(0deg,rgba(0,0,0,.5),rgba(0,0,0,.5)),linear-gradient(120deg,#8E8F91,#CBCBCD 45%,#8E8F91)',v:'white',ok:'ok',t:'Білий лінійний на затемненні 40–55% у спокійній частині кадру.'},
 {n:'Строкате фото',bg:'repeating-linear-gradient(45deg,#d97706 0 14px,#0266b1 14px 28px,#66b6e7 28px 42px,#fff 42px 56px)',v:'underlay',ok:'warn',t:'Строкатий фон заважає. Ставимо кольоровий логотип на білій підкладці або змінюємо кадр.'}];
const bgB=$('#bgBtns');bgB.innerHTML=BG.map((b,i)=>`<button class="btn-mini" data-bg="${i}" aria-pressed="${i===0}">${b.n}</button>`).join('');
function logoHTML(v,w=170){
  if(v==='color')return `<img src="${LOGO}" alt="Кольоровий логотип" style="width:${w}px">`;
  if(v==='underlay')return `<div class="underlay" style="width:${w+20}px"><img src="${LOGO}" alt="Кольоровий логотип на білій підкладці" style="width:100%"></div>`;
  return `<div style="text-align:center"><img src="${LINE}" alt="" class="${v}-line" style="width:${Math.round(w*.62)}px"><div style="font-size:12px;margin-top:8px;font-weight:600;color:${v==='white'?'#fff':'#000'}">${v==='white'?'Білий лінійний':'Чорний лінійний'} (на прикладі малого логотипа)</div></div>`;
}
function setBg(i){const b=BG[i];$('#bgStage').style.background=b.bg;$('#bgLogo').innerHTML=logoHTML(b.v);const v=$('#bgVerdict');v.className='verdict '+b.ok;v.textContent=b.t;$$('button',bgB).forEach((x,j)=>x.setAttribute('aria-pressed',j===i))}
bgB.addEventListener('click',e=>{const b=e.target.closest('[data-bg]');if(b)setBg(+b.dataset.bg)});setBg(0);


}
/* ---------- охоронне поле ---------- */
if($('#csSize')){

let csOn=true;
function cs(){const s=+$('#csSize').value;$('#csOut').textContent=s+' px';const small=s<48,img=small?SMALL:LOGO,w=small?Math.round(s*1.15):s,pad=Math.round(w/4);
  $('#csBox').innerHTML=`<div style="padding:${pad}px;position:relative"><img src="${img}" alt="" style="width:${w}px;display:block">${csOn?`<div class="zone" style="inset:0"></div><div class="zone" style="inset:${pad}px;border-color:var(--primary);background:none"></div><span class="lbl" style="left:4px;top:2px">¼ Ø = ${pad}px</span>`:''}</div>`;
  const v=$('#csVerdict');
  if(s<24){v.className='verdict bad';v.textContent=`${s} px замало навіть для малого логотипа. Мінімум малого логотипа на екрані 24 px.`}
  else if(small){v.className='verdict warn';v.textContent=`${s} px менше за 48 px, тому показано малий логотип «ХДУ». Головна емблема при такому розмірі не читається.`}
  else{v.className='verdict ok';v.textContent=`${s} px: головна емблема читається. Охоронне поле ${pad} px з кожного боку.`}}
$('#csSize').addEventListener('input',cs);$('#csToggle').addEventListener('click',e=>{csOn=!csOn;e.currentTarget.setAttribute('aria-pressed',csOn);cs()});cs();


}
/* ---------- розміщення ---------- */
{

const PL=[
 {k:'Шапка сайту',s:'Емблема 60×60 px (телефон 42 px)',v:()=>`<div class="mock"><div class="m-hd"><img src="${LOGO}" alt=""><div><b>Херсонський державний університет</b><small>Kherson State University · Sapere aude! · засновано 1917</small></div><span class="sp"></span><span class="m-burger"><i></i>Меню</span></div></div>`,
  d:['Головна кольорова емблема ліворуч, посилання на головну.','Поруч назва у 1 рядок, під нею рядок «Kherson State University · Sapere aude! · засновано 1917».','Відступ від емблеми до назви 12 px.'],x:['Малий логотип замість емблеми.','Логотип підрозділу замість емблеми ХДУ.','Анімація, тінь, обведення.']},
 {k:'Футер',s:'40–60 px',v:()=>`<div class="m-ft"><div class="brand"><img src="${LOGO}" alt="">Херсонський<br>державний університет</div><p style="color:#CBD5E1;margin:8px 0 0">Понад століття безперервного розвитку.</p></div>`,
  d:['На темному фоні кольорова емблема має білий круглий край або стоїть на білій підкладці.','Назва у 2 рядки праворуч від емблеми.'],x:['Розтягувати емблему на ширину колонки.','Ставити логотипи партнерів у бренд-колонку.']},
 {k:'Банер новини',s:'до 12% ширини банера',v:()=>`<div class="ksu-banner" style="min-height:200px"><img src="${LINE}" alt="" class="white-line" style="position:absolute;left:18px;top:16px;width:56px;z-index:1"><div class="ksu-banner__body"><h3 aria-level="2">День відкритих дверей</h3><p>18 грудня, онлайн</p></div></div>`,
  d:['Лівий верхній або лівий нижній кут, з охоронним полем ¼ діаметра.','На фото тільки біла лінійна версія на затемненні.','Один логотип ХДУ на банер.'],x:['Логотип у центрі поверх облич.','Два логотипи ХДУ на одному банері.']},
 {k:'Аватар соцмереж',s:'кругле поле 400×400 px',v:()=>`<div class="row" style="justify-content:center;gap:30px"><div style="width:170px;height:170px;border-radius:50%;background:#fff;display:grid;place-items:center;box-shadow:var(--elevation-2)"><img src="${LOGO}" alt="" style="width:150px"></div><div style="width:80px;height:80px;border-radius:50%;background:#fff;display:grid;place-items:center;box-shadow:var(--elevation-1)"><img src="${LOGO}" alt="" style="width:70px"></div></div>`,
  d:['Кольорова емблема на білому, займає 88–92% кола.','Однаковий аватар в усіх офіційних акаунтах.','Факультетські акаунти ставлять логотип факультету.'],x:['Обрізати кільце з назвою, щоб збільшити корпус.','Кольоровий фон за емблемою.']},
 {k:'Фавікон і іконка',s:'16, 32, 180, 512 px',v:()=>`<div class="row" style="gap:26px;justify-content:center;align-items:flex-end">${[16,32,64,128].map(s=>`<div style="text-align:center"><img src="${SMALL}" alt="" style="width:${s}px"><div style="font-size:12px;margin-top:4px">${s}px</div></div>`).join('')}</div>`,
  d:['Малий логотип «ХДУ», бо головна емблема на 16–32 px не читається.','Прозорий фон для фавікона, білий для іконки застосунку 180 і 512 px.'],x:['Головна емблема в 16 px.','Літера «Х» замість логотипа.']},
 {k:'Документ А4',s:'брендбук: відступи в мм',v:()=>`<div class="sheet"><img src="${LOGO}" alt="" style="position:absolute;left:9.5%;top:6.7%;width:16%"><div class="g" style="left:0;top:0;width:9.5%;height:6.7%"></div><span class="m" style="left:1%;top:1%">20 мм</span><div style="position:absolute;left:29%;top:8%;right:9.5%;font-weight:700;color:var(--primary);font-size:11px">ХЕРСОНСЬКИЙ ДЕРЖАВНИЙ УНІВЕРСИТЕТ</div><span class="m" style="left:26.5%;top:13%">3–8 мм</span><div style="position:absolute;left:9.5%;top:28%;right:9.5%;font-size:15px;font-weight:700">Заголовок документа</div><span class="m" style="left:9.5%;top:23.5%">≥ 15 мм до заголовка</span><div style="position:absolute;left:9.5%;right:9.5%;top:34%;bottom:10%;background:repeating-linear-gradient(#e2e8f0 0 2px,transparent 2px 9px)"></div></div>`,
  d:['Від краю, верху і низу аркуша від 20 мм.','Від тексту поруч 3–8 мм, від тексту під логотипом від 8 мм.','Над великим заголовком від 15 мм.'],x:['Логотип впритул до краю аркуша.','Текст ближче ніж 3 мм.']},
 {k:'Слайд презентації',s:'висота 8–10% слайда',v:()=>`<div style="aspect-ratio:16/9;max-width:520px;margin:auto;background:var(--brand-academic);border-radius:8px;position:relative;color:#fff;padding:7% 8%"><img src="${LINE}" alt="" class="white-line" style="position:absolute;right:4%;top:5%;width:9%"><div style="font-size:22px;font-weight:700;margin-top:14%">Назва доповіді</div><div style="font-size:12px;margin-top:6px;color:#C7E0F4">Прізвище І. Б., кафедра</div></div>`,
  d:['Використовуйте офіційний шаблон презентації (PPTX) з розділу «Фірмовий стиль».','Логотип у правому верхньому куті титульного і фінального слайдів.'],x:['Логотип на кожному слайді в різних місцях.','Логотип поверх графіків і таблиць.']},
 {k:'Ряд з партнерами',s:'однакова оптична висота',v:()=>`<div class="row" style="justify-content:center;gap:18px"><img src="${LOGO}" alt="" style="height:64px"><span style="width:1px;height:48px;background:var(--outline-variant)"></span><span style="height:48px;padding:0 14px;border:1px dashed var(--outline);border-radius:8px;display:grid;place-items:center;color:var(--outline);font-weight:700">ПАРТНЕР</span></div>`,
  d:['ХДУ першим, якщо університет організатор.','Відстань між логотипами від ¼ висоти емблеми.'],x:['Зменшувати ХДУ відносно партнерів.','Змішувати кольорові і білі версії в одному ряду.']}];
const plB=$('#plBtns');
$$('[data-pl]').forEach(v=>{const i=+v.dataset.pl,p=PL[i];v.innerHTML=p.v();$(`[data-pl-size="${i}"]`).textContent=p.s;$(`[data-pl-do="${i}"]`).innerHTML=p.d.map(x=>`<li>${x}</li>`).join('');$(`[data-pl-dont="${i}"]`).innerHTML=p.x.map(x=>`<li>${x}</li>`).join('')});
if(plB){plB.innerHTML=PL.map((p,i)=>`<button class="btn-mini" type="button" data-pl="${i}" aria-pressed="${i===0}">${p.k}</button>`).join('');
function setPl(i){const p=PL[i];$('#plTitle').textContent=p.k;$('#plSize').textContent=p.s;$('#plView').innerHTML=p.v();$('#plDo').innerHTML=p.d.map(x=>`<li>${x}</li>`).join('');$('#plDont').innerHTML=p.x.map(x=>`<li>${x}</li>`).join('');$$('button',plB).forEach((b,j)=>b.setAttribute('aria-pressed',j===i))}
plB.addEventListener('click',e=>{const b=e.target.closest('[data-pl]');if(b)setPl(+b.dataset.pl)});setPl(0);
}

}
/* ---------- неправильне використання ---------- */
if($('#misuse')){

const MU=[
 ['Розтягнуто','Пропорції змінено',`<img src="${LOGO}" alt="" style="width:150px;height:90px">`],
 ['Перефарбовано','Колір замінено фільтром',`<img src="${LOGO}" alt="" style="width:110px;filter:hue-rotate(140deg) saturate(1.6)">`],
 ['Обрізано поле','Кільце з назвою обрізане',`<div style="width:100px;height:100px;border-radius:50%;overflow:hidden;display:grid;place-items:center"><img src="${LOGO}" alt="" style="width:170px;max-width:none"></div>`],
 ['Повернуто','Логотип нахилено',`<img src="${LOGO}" alt="" style="width:110px;rotate:-18deg">`],
 ['Тінь і світіння','Додано ефекти',`<img src="${LOGO}" alt="" style="width:110px;filter:drop-shadow(0 0 10px #f59e0b) drop-shadow(6px 6px 0 #000)">`],
 ['Строкатий фон','Логотип губиться',`<div style="position:absolute;inset:0;background:repeating-linear-gradient(45deg,#d97706 0 12px,#0266b1 12px 24px,#66b6e7 24px 36px)"></div><img src="${LOGO}" alt="" style="width:110px;position:relative;opacity:.85">`],
 ['Замалий розмір','Емблема менше 48 px',`<img src="${LOGO}" alt="" style="width:28px">`],
 ['Немає охоронного поля','Текст впритул',`<div style="display:flex;align-items:center;gap:0;padding:0 8px"><img src="${LOGO}" alt="" style="width:70px"><b style="font-size:13px;color:var(--primary);line-height:1.1;margin-left:-2px">ХЕРСОНСЬКИЙ ДЕРЖАВНИЙ УНІВЕРСИТЕТ ВСТУП 2026</b></div>`]];
$('#misuse').innerHTML=MU.map(m=>`<figure><div class="st">${m[2]}</div><figcaption><b>${m[0]}</b>${m[1]}</figcaption></figure>`).join('');


}
/* ---------- кольори ---------- */
{

const BRAND=[['Академічна синь','#005395','100 75 15 30',1],['Темно-синій','#16315C','100 85 35 30'],['Чорний','#040700','75 68 67 90'],['Синій яскравий','#0266B1','100 60 0 0'],['Блакитний','#66B6E7','55 13 0 0'],['Світло-блакитний','#92BCE4','40 15 0 0'],['Крижаний','#C7E0F4','20 5 0 0'],['Сірий','#8E8F91','50 40 40 0'],['Світло-сірий','#CBCBCD','20 15 15 0']];
const WEB=[['Основний синій','#1E3A8A','--primary'],['CTA бурштиновий','#F59E0B','--cta'],['CTA hover','#D97706','--cta-hover'],['Бурштин доступний','#B45309','--tertiary'],['Фон сторінки','#F8FAFC','--surface'],['Картки','#FFFFFF','--surface-container-lowest'],['Основний текст','#1E293B','--on-surface'],['Приглушений текст','#475569','--on-surface-variant'],['Рамки','#CBD5E1','--outline-variant'],['Синя плашка','#DBEAFE','--primary-container'],['Бурштинова плашка','#FEF3C7','--tertiary-container'],['Помилка','#BA1A1A','--error']];
const lum=h=>{const c=h.replace('#','').match(/../g).map(x=>parseInt(x,16)/255).map(v=>v<=.03928?v/12.92:((v+.055)/1.055)**2.4);return .2126*c[0]+.7152*c[1]+.0722*c[2]};
const ratio=(a,b)=>{const x=lum(a),y=lum(b);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05)};
const ink=h=>ratio(h,'#FFFFFF')>=4.5?'#fff':'#1E293B';
if($('#swBrand'))$('#swBrand').innerHTML=BRAND.map(c=>`<button class="${c[3]?'sw--big':''}" data-copy="${c[1]}"><div class="chip" style="background:${c[1]};color:${ink(c[1])};${c[3]?'height:120px;font-size:15px':''}">${c[3]?'Основний фірмовий колір':''}</div><div class="meta"><b>${c[0]}</b>CMYK ${c[2]}<br><code>${c[1]}</code></div></button>`).join('');
if($('#swWeb'))$('#swWeb').innerHTML=WEB.map(c=>`<button data-copy="var(${c[2]})"><div class="chip" style="background:${c[1]};color:${ink(c[1])}">Aa</div><div class="meta"><b>${c[0]}</b><code>var(${c[2]})</code><br><code>${c[1]}</code></div></button>`).join('');
document.addEventListener('click',e=>{const b=e.target.closest('[data-copy]');if(b)copy(b.dataset.copy)});

if($('#fgSel')){
const ALL=[...WEB.map(c=>[c[0]+' '+c[1],c[1]]),...BRAND.map(c=>[c[0]+' (друк) '+c[1],c[1]])];
const fg=$('#fgSel'),bg=$('#bgSel');
fg.innerHTML=ALL.map(c=>`<option value="${c[1]}">${c[0]}</option>`).join('');bg.innerHTML=fg.innerHTML;
fg.value='#1E293B';bg.value='#F59E0B';
function contrast(){const r=ratio(fg.value,bg.value);$('#pairDemo').style.cssText=`background:${bg.value};color:${fg.value}`;$('#ratio').textContent=r.toFixed(2)+':1';
 const v=r>=7?['ok','AAA: підходить для будь-якого тексту.']:r>=4.5?['ok','AA: підходить для основного тексту.']:r>=3?['warn','Тільки для великих заголовків від 24 px або жирних від 19 px.']:['bad','Не проходить. Ця пара не для тексту.'];
 $('#ratioV').className='verdict '+v[0];$('#ratioV').textContent=v[1]}
fg.addEventListener('change',contrast);bg.addEventListener('change',contrast);contrast();


}
}
/* ---------- мегаменю ---------- */

/* макети шапки в масштабі: справжні розміри kspu.edu, зменшені під ширину блока */
const zoomFit=()=>$$('.zoomfit').forEach(el=>{el.style.zoom=1;el.style.width='max-content';const nat=el.offsetWidth,par=el.parentElement,avail=par.clientWidth;
 if(nat<=avail){el.style.width='';el.style.setProperty('--zf',1);par.classList.remove('zoomfit-wrap');return}
 const z=Math.max(avail/nat,.42);el.style.width=nat+'px';el.style.zoom=z;el.style.setProperty('--zf',z);par.classList.toggle('zoomfit-wrap',nat*z>avail+1)});
if($('.zoomfit')){zoomFit();addEventListener('resize',zoomFit);document.fonts&&document.fonts.ready.then(zoomFit)}
if($('#megaTop')||$('#phList')){
/* справжнє меню kspu.edu (грудень 2026): розділи, групи і пункти */
const MENU=[
 ['Університет',[['Керівництво та структура',['Ректорат','Помічники ректора','Вчена рада','Наглядова рада','Факультети','Відділи і служби','Бериславський фаховий педагогічний коледж імені В.Ф. Беньковського','Генічеський фаховий коледж','Навчально-тренувальний центр','Структура ХДУ']],['Ідентичність, визнання та медіа',['Декларація корпоративної культури ХДУ','Пам’ятний меморіал','Галерея пам’яті','Фірмовий стиль університету','Наші випускники','Медіа про нас','Вимірювання й рейтинги','Матеріально-технічна база']]]],
 ['Освіта',[['Організація та документи ОП',['Ліцензія','Сертифікати про акредитацію','Сертифікатні програми','Каталог вибіркових освітніх компонент','Мова (мови) освітнього процесу']],['Якість та інклюзивність',['Відомості про самооцінювання освітніх програм','Результати моніторингу якості освіти','Академічна доброчесність','Інклюзивний простір','Умови доступності закладу освіти для навчання осіб з особливими освітніми потребами']]]],
 ['Наука',[['Структура, НДР та видання',['Відділ аспірантури та докторантури','Спеціалізовані вчені ради','Науково-технічна рада','Наукові школи','Науково-дослідні лабораторії','Тематика НДР і наукових послуг, напрями наукової діяльності','Наукові видання','Наукові фахові видання','Інтелектуальна власність']],['Події, молоді вчені та регламент',['Наукові конференції','Дні науки','Конкурси, стипендії, премії для науковців','Наукове товариство студентів, аспірантів, докторантів і молодих учених','Студентські олімпіади','Конкурси студентських наукових робіт','Результати наукової й науково-технічної діяльності університету','Положення, що регламентують наукову діяльність']]]],
 ['Викладачу',[[null,['Навчальні плани та робочі навчальні плани 2026/2027','Підвищення кваліфікації і стажування','Сервіси та інформаційні ресурси','Кадровий склад закладу освіти згідно з ліцензійними умовами','Штатний розпис на поточний рік','Первинна профспілкова організація співробітників ХДУ']]]],
 ['Студенту',[['Навчання та фінанси',['Розклад занять та екзаменаційної сесії','Розклад дзвінків','Стипендіальне забезпечення','Реквізити для оплати','Індексація вартості навчання','Дистанційне навчання під час карантину']],['Життя, права та підтримка',['Студентське самоврядування','Волонтерська діяльність','Положення про врегулювання конфліктних ситуацій','Порядок реагування на випадки','Правила військового обліку призовників, військовозобов’язаних та резервістів','Контракт 18-24']]]],
 ['Прозорість',[['Установчі та нормативні документи',['Статут Херсонського державного університету','Стратегія розвитку Херсонського державного університету','План-регламент роботи ХДУ','Правила внутрішнього розпорядку','Документи, якими регулюється освітній процес','Нормативні накази та розпорядження','Договори, угоди, меморандуми про співпрацю']],['Фінанси, звітність та публічна інформація',['Кошторис університету на поточний рік','Фінансова інформація','Конкурсні торги державних закупівель','Інформація щодо проведення тендерних процедур','Укладені договори оренди державного майна','Звіти про роботу ректора','Вибори ректора 2023','Статистика відвідування сторінок']]]],
 ['Абітурієнту',[[null,['Приймальна комісія','Зимовий вступ','Освітні програми','Вартість навчання','Платні освітні послуги','Додаткові освітні послуги','Освітній Центр Крим - Україна; Донбас - Україна','Навчання іноземних громадян']]]],
 ['Контакти',[[null,['Контакти та підрозділи','Карта проїзду та зворотний зв’язок']]]]];
const ddHtml=groups=>{const cols=groups.length>1;return {cls:cols?'m-dd m-dd--cols':'m-dd m-dd--flat',html:groups.map(([t,items])=>`<div class="m-dd__g">${t?`<p class="m-dd__t">${esc(t)}</p>`:''}<ul>${items.map(x=>`<li><a href="#menu">${esc(x)}</a></li>`).join('')}</ul></div>`).join('')}};
if($('#megaTop')){
 const top=$('#megaTop'),dd=$('#megaDd'),mock=$('#megaMock');
 top.innerHTML=MENU.map(([t],i)=>`<li><button type="button" data-m="${i}" aria-expanded="false" aria-controls="megaDd">${esc(t)}</button></li>`).join('');
 const close=()=>{dd.hidden=true;$$('button',top).forEach(b=>b.setAttribute('aria-expanded','false'))};
 const open=b=>{const i=+b.dataset.m,o=ddHtml(MENU[i][1]);dd.className=o.cls;dd.innerHTML=o.html;dd.hidden=false;$$('button',top).forEach(x=>x.setAttribute('aria-expanded',x===b));
  const mr=mock.getBoundingClientRect(),br=b.getBoundingClientRect(),hd=$('.m-hd',mock).getBoundingClientRect();dd.style.top=(hd.bottom-mr.top)+'px';
  const w=dd.offsetWidth;let l=br.left-mr.left;if(i>=MENU.length-2)l=br.right-mr.left-w;dd.style.left=Math.max(8,Math.min(l,mr.width-w-8))+'px'};
 top.addEventListener('click',e=>{const b=e.target.closest('[data-m]');if(!b)return;b.getAttribute('aria-expanded')==='true'?close():open(b)});
 top.addEventListener('mouseover',e=>{const b=e.target.closest('[data-m]');if(b&&matchMedia('(hover:hover)').matches)open(b)});
 mock.addEventListener('mouseleave',()=>{if(matchMedia('(hover:hover)').matches)close()});
 document.addEventListener('keydown',e=>{if(e.key==='Escape')close()});
 const reopen=()=>{const b=$('[aria-expanded="true"]',top);if(b)open(b)};
 zoomFit();open($('button',top));addEventListener('resize',reopen);document.fonts&&document.fonts.ready.then(()=>{zoomFit();reopen()});
}
if($('#phList')){
 const L=$('#phList');
 L.innerHTML=MENU.map(([t,g],i)=>`<div class="m-mlist__i"><a href="#menu-mobile">${esc(t)}</a><button type="button" class="m-mlist__c" aria-expanded="false" aria-controls="phSub${i}" aria-label="Розгорнути ${esc(t)}"></button><ul id="phSub${i}" hidden>${g.flatMap(x=>x[1]).slice(0,8).map(x=>`<li><a href="#menu-mobile">${esc(x)}</a></li>`).join('')}</ul></div>`).join('');
 L.addEventListener('click',e=>{const c=e.target.closest('.m-mlist__c');if(!c)return;const o=c.getAttribute('aria-expanded')!=='true';$$('.m-mlist__c',L).forEach(x=>{x.setAttribute('aria-expanded','false');$('#'+x.getAttribute('aria-controls')).hidden=true});c.setAttribute('aria-expanded',o);$('#'+c.getAttribute('aria-controls')).hidden=!o});
 $('#phBtn').addEventListener('click',e=>{const o=L.hidden;L.hidden=!o;e.currentTarget.setAttribute('aria-expanded',o)});
}
}
/* ---------- галерея ---------- */
if($('#gal')){

const GL=[['Головний корпус','#005395','#66B6E7'],['Бібліотека','#16315C','#0266B1'],['Ботанічний сад','#0266B1','#C7E0F4'],['Лабораторія','#16315C','#92BCE4'],['Спортзал','#005395','#8E8F91'],['Випуск 2026','#0266B1','#16315C']];
const pic=g=>'data:image/svg+xml;charset=utf-8,'+encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300"><defs><linearGradient id="a" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${g[1]}"/><stop offset="1" stop-color="${g[2]}"/></linearGradient></defs><rect width="400" height="300" fill="url(#a)"/></svg>`);
$('#gal').innerHTML=GL.map((g,i)=>`<figure class="ksu-gallery__item"><a href="#" data-g="${i}" aria-label="Відкрити фото: ${g[0]}"><img src="${pic(g)}" alt="${g[0]} (умовне фото)" width="400" height="300"></a><figcaption>${g[0]}</figcaption></figure>`).join('');
let gi=0,lastF=null;
const lbSet=()=>{const g=GL[gi];$('#lbImg').src=pic(g);$('#lbImg').alt=g[0]+' (умовне фото)';$('#lbCap').textContent=g[0]+' · '+(gi+1)+' з '+GL.length};
closeLb=function(){if($('#lb').classList.contains('is-open')){$('#lb').classList.remove('is-open');lastF&&lastF.focus()}}
$('#gal').addEventListener('click',e=>{const b=e.target.closest('[data-g]');if(!b)return;e.preventDefault();lastF=b;gi=+b.dataset.g;lbSet();$('#lb').classList.add('is-open');$('#lbClose').focus()});
$('#lbClose').addEventListener('click',closeLb);
$('#lbPrev').addEventListener('click',()=>{gi=(gi-1+GL.length)%GL.length;lbSet()});
$('#lbNext').addEventListener('click',()=>{gi=(gi+1)%GL.length;lbSet()});
$('#lb').addEventListener('click',e=>{if(e.target.id==='lb')closeLb()});
addEventListener('keydown',e=>{if(!$('#lb').classList.contains('is-open'))return;if(e.key==='ArrowRight')$('#lbNext').click();if(e.key==='ArrowLeft')$('#lbPrev').click()});


}
/* ---------- форма ---------- */
if($('#fDemo')){

$('#fDemo').addEventListener('submit',e=>{e.preventDefault();let ok=true;$$('.field',e.target).forEach(f=>{const i=$('.inp',f);const bad=!i.value.trim()||(i.type==='email'&&!/^\S+@\S+\.\S+$/.test(i.value));f.classList.toggle('invalid',bad);i.setAttribute('aria-invalid',bad);if(bad&&ok){i.focus();ok=false}});$('#fOk').hidden=!ok});


}
/* ---------- чекліст ---------- */
if($('#chk')){

const CK=[['Заголовок H1 один і пояснює зміст','Без крапки в кінці, без усіх великих літер'],['Новина, а не окрема сторінка','Якщо текст має дату і застаріє, це новина'],['Анонс 2–4 речення','Зрозумілий без відкриття новини, не копія першого абзацу'],['Ієрархія заголовків без пропусків','H2 → H3, жирний текст не замінює заголовок'],['Текст без ручних шрифтів і кольорів','Після вставки з Word натиснуто «🪄 Чистка»'],['Посилання мають зрозумілий текст','Немає «тут», «детальніше», голих адрес'],['Зовнішні посилання відкриваються в новій вкладці','target="_blank" rel="noopener"'],['Документи в PDF з мета-рядком','наказ № …, дата · PDF'],['Фото потрібного розміру і з alt','Фото новини в полі «Фото новини»: 1200–1600 px, до 500 КБ'],['Серія фото оформлена галереєю','Від 3 фото, не підряд у тексті'],['Кнопка дії одна на екран','Бурштинова, напис дієсловом'],['Логотип у правильній версії і з полем','Див. «Версії логотипа і фон»'],['Кольори тільки з палітри','Токени var(--…), без бірюзового'],['Пошта і телефон є посиланнями','mailto: і tel:'],['Англійська версія: переклад перечитано або вкладка English порожня','Kherson State University (KSU), не ХДУ'],['Дати «показувати від / до» виставлені','Для оголошень з дедлайном'],['На головну: запропоновано в агрегатор','Вичитано до пропозиції'],['Сторінку перевірено на телефоні','Меню, таблиці, банер не ламаються'],['Відкрито «Переглянути на сайті»','Перевірено, як виглядає насправді']];
const KEY='ksu-guide-checklist-v2';let st={};try{st=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}
$('#chk').innerHTML=CK.map((c,i)=>`<li><input type="checkbox" id="c${i}" ${st[i]?'checked':''}><label for="c${i}"><b>${c[0]}</b><small>${c[1]}</small></label></li>`).join('');
function ckUpd(){const n=$$('#chk input:checked').length;$('#chkBar').style.width=(n/CK.length*100)+'%';$('#chkTxt').textContent=n===CK.length?'Усе перевірено, можна публікувати':`Перевірено ${n} з ${CK.length}`}
$('#chk').addEventListener('change',e=>{st[e.target.id.slice(1)]=e.target.checked;try{localStorage.setItem(KEY,JSON.stringify(st))}catch(x){}ckUpd()});
$('#chkReset').addEventListener('click',()=>{st={};try{localStorage.removeItem(KEY)}catch(x){}$$('#chk input').forEach(i=>i.checked=false);ckUpd()});ckUpd();


}

}
/* ---------- конструктор лок-апу ---------- */
if(document.getElementById('lkbOpt')){(function(){
const g=id=>document.getElementById(id),esc=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const img=(document.querySelector('.lk .art img')||{}).getAttribute?document.querySelector('.lk .art img').getAttribute('src'):'';
const MAP={C:[5,3],D:[3,5],E:[5,3,4],F:[3,4],G:[3,5],H:[5,3,4],I:[5,3],L:[5,3]};
function draw(){const o=g('lkbOpt').value,v={3:g('lkb3').value.trim(),4:g('lkb4').value.trim(),5:g('lkb5').value.trim()};
 if(o==='I'){v[5]='Kherson State University'}
 const art=g('lkbArt'),stack=(o==='G'||o==='H'),inv=o==='L';
 art.className='art'+(stack?' stack':'');art.style.background=inv?'var(--brand-navy)':'';
 const lines=MAP[o].map(n=>`<div class="l${n}"${inv?` style="color:${n===3?'#fff':'#C7E0F4'}"`:''}>${esc(v[n]||'—')}</div>`).join('');
 const em=inv?`<span class="underlay" style="width:66px;padding:4px"><img src="${img}" alt="" style="width:100%"></span>`:`<img src="${img}" alt="">`;
 art.innerHTML=stack?em+lines:em+'<div class="bar"'+(inv?' style="background:rgba(255,255,255,.4)"':'')+'></div><div>'+lines+'</div>';
 const out=[];const t3=v[3];
 if(t3&&t3===t3.toUpperCase()&&/[А-ЯA-ZІЇЄҐ]{4}/.test(t3))out.push(['bad','Рядок 3 набраний великими. Пишіть звичайним регістром.']);
 if(t3.length>60)out.push(['warn','Рядок 3 довший за 60 знаків: перенесіть за змістом або візьміть вертикальний варіант G чи H.']);
 if(MAP[o].includes(4)&&v[4].length>45)out.push(['warn','Рядок 4 довший за 45 знаків.']);
 if(/\bХДУ\b/.test(t3))out.push(['warn','Абревіатура ХДУ в назві підрозділу: краще повна назва університету в рядку 5.']);
 if(o==='I'&&/[А-Яа-яІіЇїЄєҐґ]/.test(t3))out.push(['bad','Англійський варіант: назва підрозділу має бути англійською.']);
 if(MAP[o].length===3&&stack&&t3.length>40)out.push(['warn','Вертикальний лок-ап з трьома рядками і довгою назвою займе багато місця.']);
 if(!out.length)out.push(['ok','Лок-ап відповідає правилам: '+MAP[o].map(n=>'рядок '+n).join(', ')+'.']);
 g('lkbOut').innerHTML=out.map(x=>`<li class="verdict ${x[0]}">${x[1]}</li>`).join('');}
['lkbOpt','lkb3','lkb4','lkb5'].forEach(id=>g(id).addEventListener('input',draw));draw();})()}
/* ---------- вкладки макетів ---------- */
document.querySelectorAll('.tpl-tabs').forEach(tl=>{const bs=[...tl.querySelectorAll('[data-tpl-tab]')],ps=[...document.querySelectorAll('[data-tpl-panel]')];
bs.forEach(b=>b.addEventListener('click',()=>{bs.forEach(x=>x.setAttribute('aria-selected',x===b));ps.forEach(p=>p.hidden=p.dataset.tplPanel!==b.dataset.tplTab)}))});
/* ---------- копіювання: звернення і посилання ---------- */
(function(){const say=t=>{const el=document.getElementById('toast');if(el){el.textContent=t;el.classList.add('on');setTimeout(()=>el.classList.remove('on'),1800)}};
const copy=(t,msg)=>{(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(()=>say(msg),()=>say('Не вдалося скопіювати'))};
document.querySelectorAll('.hb-msg').forEach(m=>{if(m.querySelector('.hb-msg__copy'))return;const b=document.createElement('button');b.type='button';b.className='hb-msg__copy';b.textContent='Скопіювати';b.addEventListener('click',()=>copy([...m.querySelectorAll('p')].map(p=>p.textContent).join('\n'),'Текст звернення скопійовано'));m.appendChild(b)});
document.querySelectorAll('[data-copy-link]').forEach(b=>b.addEventListener('click',()=>{copy(location.href,'Посилання скопійовано');b.classList.add('is-copied');setTimeout(()=>b.classList.remove('is-copied'),2000)}));})();
/* блок з горизонтальною прокруткою (код, таблиця, макет) доступний з клавіатури */
(()=>{const LBL=el=>el.tagName==='PRE'?'Код':el.classList.contains('scroll')?'Таблиця':'Макет';
 const f=()=>document.querySelectorAll('pre,.scroll,.zoomfit-wrap,.demo__view').forEach(el=>{const on=el.scrollWidth>el.clientWidth+1;
  if(on&&!el.dataset.kb){el.dataset.kb=1;el.tabIndex=0;if(el.tagName!=='PRE')el.setAttribute('role','region');if(!el.hasAttribute('aria-label'))el.setAttribute('aria-label',LBL(el)+' (гортається вбік)')}
  else if(!on&&el.dataset.kb){delete el.dataset.kb;el.removeAttribute('tabindex');el.removeAttribute('aria-label');if(el.tagName!=='PRE')el.removeAttribute('role')}});
 f();addEventListener('resize',f);document.addEventListener('click',e=>{if(e.target.closest('[data-code],.tpl-tabs,[data-pl]'))setTimeout(f,0)})})();
