"""Стартовий шаблон «Сайт у стилі ХДУ» для студентів.
Збирає папку ../starter/ (робочий приклад) і архів ../starter/ksu-starter.zip.
CSS береться з файлів гайда без змін значень: токени і стилі шапки/футера з style.css
(вони повторюють kspu.edu/css/site.css), компоненти з kspu-official.css (дослівна копія kspu.edu)."""
import os, re, shutil, zipfile, html
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.dirname(HERE)
OUT=os.path.join(ROOT,'starter')
e=html.escape

def _css():
    s=open(os.path.join(ROOT,'style.css'),encoding='utf-8').read()
    fonts='\n'.join(l.replace('url(fonts/','url(../fonts/') for l in s.splitlines() if l.startswith('@font-face'))
    i=s.index(':root{color-scheme:light;');j=s.index('/* короткі імена',i)
    tokens=s[i:j].rstrip()+'\n}'
    def cut(a,b):
        x=s.index(a);y=s.index(b,x);return s[x:y]
    base=cut('*{box-sizing:border-box}','/* ---------- сітка сторінки')
    base='\n'.join(l for l in base.splitlines() if '.qres' not in l and 'pre{' not in l and '.scroll{' not in l)
    base=base.replace('(min-width:1421px)','(min-width:1025px)').replace('(max-width:1420px)','(max-width:1024px)')
    base=re.sub(r'/\* у гайді [^*]*\*/','/* меню в рядок від 1025 px, кнопка «Меню» до 1024 px, як на kspu.edu */',base)
    crumbs=cut('/* ---------- хлібні крихти','/* ---------- головна гайда')
    foot=cut('/* ---------- футер (.site-footer)','/* ---------- кнопка «Нагору»')
    top=cut('/* ---------- кнопка «Нагору»','/* ---------- службові елементи гайда')
    return fonts,tokens,base+crumbs+foot+top

HEAD_NOTE='/* Стартовий шаблон «Сайт у стилі ХДУ», 2026.\n   {w}\n   Не змінюйте значення в цьому файлі. Власні правила пишіть у css/site.css. */\n'
LAYOUT='''/* Стартовий шаблон «Сайт у стилі ХДУ»: ваші власні стилі.
   Тут лежить сітка сторінок шаблону. Додавайте сюди свої правила,
   але беріть кольори, радіуси і тіні тільки з токенів (var(--primary) тощо). */
.site-main{max-width:1200px;margin:1.25rem auto 0;padding:0 clamp(1rem,3vw,2rem)}
/* основний блок як .module на kspu.edu: біла картка з верхньою смугою 70/30 */
.module{background:linear-gradient(90deg,var(--primary) 0 70%,var(--cta) 70% 100%) top/100% 4px no-repeat,var(--surface-container-lowest);border:1px solid var(--outline-variant);border-radius:var(--shape-md);padding:clamp(1rem,3vw,2rem);margin:0 0 1.25rem}
.module > :first-child{margin-top:0}
.lead{font-size:1.02rem;line-height:1.55;color:var(--on-surface-variant);max-width:62ch}
.actions{display:flex;flex-wrap:wrap;gap:.6rem;align-items:center;margin:1rem 0 0}
.grid-2{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,22rem),1fr));gap:1.25rem}
.contact-list{list-style:none;margin:0;padding:0}
.contact-list li{padding:.5rem 0;border-bottom:1px solid var(--outline-variant)}
/* на телефоні лишаємо кнопку «Сайт ХДУ» у службовій панелі */
@media (max-width:1024px){.utility-nav__cta span{display:inline}}
@media (max-width:700px){.utility-nav__cta{display:inline-flex}.utility-nav__spacer{display:block}}
.contact-list b{display:block;font-size:.8rem;font-weight:600;color:var(--on-surface-variant)}
'''

JS='''/* Стартовий шаблон «Сайт у стилі ХДУ»: меню, підменю, кнопка «Нагору». */
(function(){
  var nav=document.querySelector('.site-nav'),bt=document.querySelector('.site-nav__burger');
  function closeItems(except){document.querySelectorAll('.site-nav__item--open').forEach(function(li){if(li===except)return;li.classList.remove('site-nav__item--open');li.querySelector('.site-nav__caret').setAttribute('aria-expanded','false')})}
  function closeMenu(){if(nav&&nav.classList.contains('site-nav--open')){nav.classList.remove('site-nav--open');bt.setAttribute('aria-expanded','false');return true}return false}
  if(bt)bt.addEventListener('click',function(){var o=nav.classList.toggle('site-nav--open');bt.setAttribute('aria-expanded',o)});
  document.querySelectorAll('.site-nav__caret').forEach(function(b){b.addEventListener('click',function(){var li=b.parentElement,o=!li.classList.contains('site-nav__item--open');closeItems(li);li.classList.toggle('site-nav__item--open',o);b.setAttribute('aria-expanded',o)})});
  document.addEventListener('click',function(ev){if(!ev.target.closest('.site-nav__item'))closeItems();if(!ev.target.closest('.site-nav'))closeMenu()});
  document.addEventListener('keydown',function(ev){if(ev.key==='Escape'){closeItems();if(closeMenu())bt.focus()}});
  var tt=document.getElementById('toTop');
  if(tt){var f=function(){tt.classList.toggle('to-top--visible',window.scrollY>600)};window.addEventListener('scroll',f,{passive:true});f();
    tt.addEventListener('click',function(){window.scrollTo({top:0,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});document.getElementById('main').focus({preventScroll:true})})}
})();
'''

SOC=[('https://www.facebook.com/khersonstateuniversity/','Facebook','<path d="M13.5 21v-7h2.4l.4-3h-2.8V9.1c0-.9.3-1.5 1.6-1.5h1.3V4.9c-.3 0-1.1-.1-2-.1-2 0-3.4 1.2-3.4 3.5V11H8.5v3H11v7h2.5Z"/>','fill="currentColor"'),
('https://instagram.com/kherson_state_university','Instagram','<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r="1" fill="currentColor" stroke="none"/>','fill="none" stroke="currentColor" stroke-width="2"'),
('https://t.me/ksuniver','Telegram','<path d="m21.9 4.3-3 15.1c-.2 1-.8 1.2-1.6.8l-4.5-3.3-2.2 2.1c-.2.2-.4.4-.9.4l.3-4.6L18.5 7c.4-.3-.1-.5-.6-.2L7.6 13.3l-4.4-1.4c-1-.3-1-1 .2-1.4l17.2-6.6c.8-.3 1.5.2 1.3.4Z"/>','fill="currentColor"'),
('https://www.youtube.com/KSU1917/','YouTube','<path d="M23 12s0-3.9-.5-5.6c-.3-1-1.1-1.8-2.1-2C18.6 4 12 4 12 4s-6.6 0-8.4.4c-1 .3-1.8 1-2.1 2C1 8.2 1 12 1 12s0 3.9.5 5.6c.3 1 1.1 1.8 2.1 2 1.8.4 8.4.4 8.4.4s6.6 0 8.4-.4c1-.3 1.8-1 2.1-2 .5-1.7.5-5.6.5-5.6ZM9.8 15.5v-7l6 3.5-6 3.5Z"/>','fill="currentColor"'),
('https://www.linkedin.com/school/kherson-state-university','LinkedIn','<path d="M6.5 8.5H3.8V21h2.7V8.5ZM5.1 7.3a1.6 1.6 0 1 0 0-3.3 1.6 1.6 0 0 0 0 3.3ZM21 13.9c0-3-1.6-4.4-3.8-4.4-1.7 0-2.5 1-3 1.6V8.5h-2.7V21h2.7v-6.2c0-1.6.9-2.5 2.1-2.5 1.2 0 1.9.8 1.9 2.5V21H21v-7.1Z"/>','fill="currentColor"')]
def soc(size):return ''.join(f'<a href="{u}" rel="noopener" aria-label="{n}" title="{n}"><svg viewBox="0 0 24 24" width="{size}" height="{size}" {a} aria-hidden="true">{p}</svg></a>' for u,n,p,a in SOC)

PROJECT='Назва проєкту'
PAGES=[('index.html','Головна'),('about.html','Про нас'),('news.html','Новини'),('contacts.html','Контакти')]

def nav(cur):
    o='<ul class="site-nav__list" id="main-menu">'
    for f,t in PAGES:
        cu=' aria-current="page"' if f==cur else ''
        act=' class="site-nav__active"' if f==cur else ''
        if f=='about.html':
            o+=(f'<li class="site-nav__item site-nav__item--has-children"><a href="{f}"{act}{cu}>{t}</a>'
                f'<button type="button" class="site-nav__caret" aria-expanded="false" aria-label="Розгорнути «{t}»"></button>'
                '<ul class="site-nav__dropdown"><li><a href="about.html#team">Команда</a></li><li><a href="about.html#docs">Документи</a></li><li><a href="about.html#faq">Питання і відповіді</a></li></ul></li>')
        else:
            o+=f'<li class="site-nav__item"><a href="{f}"{act}{cu}>{t}</a></li>'
    return o+'</ul>'

def crumbs(t):
    return f'<nav class="breadcrumbs" aria-label="Хлібні крихти"><ol><li><a href="index.html">Головна</a></li><li aria-current="page">{t}</li></ol></nav>'

def layout(fn,title,desc,body,crumb=True):
    t=title if fn=='index.html' else f'{title} — {PROJECT}'
    return f'''<!DOCTYPE html>
<html lang="uk">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<!-- ЗАМІНІТЬ: назва сторінки і опис для пошуковиків -->
<title>{e(t)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#1E3A8A">
<meta property="og:title" content="{e(t)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:locale" content="uk_UA">
<link rel="icon" href="favicon.ico" sizes="16x16 32x32 48x48 64x64">
<link rel="preload" href="fonts/montserrat-cyrillic-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/ksu-fonts.css">
<link rel="stylesheet" href="css/ksu-tokens.css">
<link rel="stylesheet" href="css/ksu-base.css">
<link rel="stylesheet" href="css/ksu-components.css">
<link rel="stylesheet" href="css/site.css">
</head>
<body>
<a class="skip-link" href="#main">Перейти до вмісту</a>
<!-- Службова панель: посилання на сайт університету обов'язкове -->
<nav class="utility-nav" aria-label="Службові посилання">
 <div class="utility-nav__inner">
  <div class="utility-nav__social" aria-label="Університет у соцмережах">{soc(15)}</div>
  <span class="utility-nav__spacer"></span>
  <a class="utility-nav__cta" href="https://kspu.edu/" rel="noopener" aria-label="Сайт ХДУ (kspu.edu)"><svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7"/><path d="M8 7h9v9"/></svg><span>Сайт ХДУ</span></a>
 </div>
</nav>
<!-- Шапка: емблема ХДУ + назва проєкту (лок-ап D), посилання на головну вашого сайту -->
<header class="site-header">
 <a class="site-header__logo" href="index.html"><img src="img/logo-main-color.webp" alt="Емблема ХДУ" width="60" height="60"><span class="site-header__wordmark"><strong>{PROJECT}</strong><small>Херсонський державний університет</small></span></a>
 <nav class="site-nav site-nav--inline" aria-label="Основне меню"><div class="site-nav__bar">
  <button type="button" class="site-nav__burger" aria-expanded="false" aria-controls="main-menu"><span class="site-nav__burger-lines" aria-hidden="true"><span></span><span></span><span></span></span>Меню</button>
  {nav(fn)}
 </div></nav>
</header>
<main id="main" class="site-main" tabindex="-1">
{crumbs(title) if crumb and fn!='index.html' else ''}
{body}
</main>
<!-- Футер: назва університету, посилання на kspu.edu і політику конфіденційності обов'язкові -->
<footer class="site-footer">
 <div class="site-footer__grid">
  <div class="site-footer__col site-footer__brand">
   <div class="site-footer__logo"><img src="img/logo-main-color.webp" alt="" width="60" height="60" loading="lazy"><span>Херсонський<br>державний університет</span></div>
   <p class="site-footer__tagline">{PROJECT}: проєкт студентів Херсонського державного університету. ЗАМІНІТЬ: одне речення про ваш проєкт.</p>
  </div>
  <div class="site-footer__col"><h2>Сторінки</h2><ul>{"".join(f'<li><a href="{f}">{t}</a></li>' for f,t in PAGES)}</ul></div>
  <div class="site-footer__col"><h2>Університет</h2><ul><li><a href="https://kspu.edu/" rel="noopener">Сайт ХДУ</a></li><li><a href="https://kspu.edu/About/structure" rel="noopener">Структура університету</a></li><li><a href="https://kspu.edu/About/Identity" rel="noopener">Фірмовий стиль</a></li><li><a href="https://kspu.edu/Contacts" rel="noopener">Контакти ХДУ</a></li></ul></div>
  <div class="site-footer__col"><h2>Контакти проєкту</h2><ul><li><a href="contacts.html">Як з нами зв'язатися</a></li><li>ЗАМІНІТЬ: пошта проєкту @ksu.ks.ua</li></ul></div>
 </div>
 <div class="site-footer__policies"><a href="https://kspu.edu/privacy-policy" rel="noopener">Політика конфіденційності ХДУ</a><a href="contacts.html#a11y">Доступність</a></div>
 <div class="site-footer__bottombar"><span>© 2026 {PROJECT} · Херсонський державний університет</span><span class="site-footer__social">{soc(22)}</span></div>
</footer>
<button type="button" class="to-top" id="toTop" aria-label="Нагору" title="Нагору"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m18 15-6-6-6 6"/></svg></button>
<script src="js/ksu-nav.js"></script>
</body>
</html>
'''

def news_item(img,title,desc,date,iso):
    return (f'<article class="news-item"><a class="news-item__thumb-link" href="news.html" tabindex="-1" aria-hidden="true"><img class="news-item__thumb" src="img/{img}" alt="" width="168" height="112" loading="lazy"></a>'
            f'<div class="news-item__body"><h3 class="news-item__title"><a href="news.html">{title}</a></h3><div class="news-item__description">{desc}</div>'
            f'<div class="news-item__meta"><time datetime="{iso}">{date}</time></div></div></article>')
N1=news_item('photo-1.svg','Заголовок першої новини: 40–90 символів','Анонс у 2–4 речення: що сталося, коли і для кого. Без «Детальніше» у тексті.','10 грудня 2026','2026-12-10')
N2=news_item('photo-2.svg','Заголовок другої новини','Анонс другої новини. Фото горизонтальне, 1200–1600 px, до 500 КБ.','3 грудня 2026','2026-12-03')
N3=news_item('photo-3.svg','Заголовок третьої новини','Анонс третьої новини. Дата у форматі «3 грудня 2026».','28 листопада 2026','2026-11-28')

def build():
    if os.path.isdir(OUT):shutil.rmtree(OUT)
    for d in ('css','js','img','fonts'):os.makedirs(os.path.join(OUT,d))
    fonts,tokens,base=_css()
    W=lambda p,s:open(os.path.join(OUT,p),'w',encoding='utf-8').write(s)
    W('css/ksu-fonts.css',HEAD_NOTE.format(w='Шрифти Montserrat (текст) і Inter italic (курсив), як на kspu.edu. Ліцензія SIL OFL 1.1: fonts/OFL-*.txt.')+fonts+'\n')
    W('css/ksu-tokens.css',HEAD_NOTE.format(w='Токени kspu.edu (:root з https://kspu.edu/css/site.css) і палітра брендбука ХДУ.')+tokens+'\n')
    W('css/ksu-base.css',HEAD_NOTE.format(w='Базові стилі, службова панель, шапка, меню, хлібні крихти, футер і кнопка «Нагору» за зразком kspu.edu.')+base)
    W('css/ksu-components.css',open(os.path.join(ROOT,'kspu-official.css'),encoding='utf-8').read())
    W('css/site.css',LAYOUT)
    W('js/ksu-nav.js',JS)
    for f in ('logo-main-color.webp','photo-1.svg','photo-2.svg','photo-3.svg','portrait.svg'):
        shutil.copy(os.path.join(ROOT,'img',f),os.path.join(OUT,'img',f))
    for f in os.listdir(os.path.join(ROOT,'fonts')):
        if f.startswith('montserrat') or f.startswith('inter') or f.startswith('OFL'):
            shutil.copy(os.path.join(ROOT,'fonts',f),os.path.join(OUT,'fonts',f))
    shutil.copy(os.path.join(ROOT,'favicon.ico'),os.path.join(OUT,'favicon.ico'))
    W('index.html',layout('index.html',PROJECT,'ЗАМІНІТЬ: один рядок про проєкт до 160 символів.',
      '<div class="module"><h1>'+PROJECT+'</h1><p class="lead">ЗАМІНІТЬ: два-три речення про те, що це за проєкт, для кого він і що тут можна зробити.</p>'
      '<div class="actions"><a class="btn-cta" href="contacts.html">Головна дія, наприклад «Подати заявку»</a><a class="btn-outline-light" href="about.html">Про проєкт</a></div></div>'
      '<div class="module"><h2>Новини</h2><div class="news-list">'+N1+N2+N3+'</div><p class="actions"><a class="btn-outline-light" href="news.html">Усі новини</a></p></div>'
      '<div class="module"><h2>Корисні посилання</h2><ul class="doc-list"><li><a href="about.html#docs">Положення про проєкт</a><span class="doc-meta">PDF, 240 КБ</span></li><li><a href="https://kspu.edu/About/Identity" rel="noopener">Фірмовий стиль ХДУ</a><span class="doc-meta">kspu.edu</span></li></ul></div>'))
    W('about.html',layout('about.html','Про нас','ЗАМІНІТЬ: хто ми і чим займаємося.',
      '<div class="module"><h1>Про нас</h1><p class="lead">ЗАМІНІТЬ: коротко про мету проєкту, хто його веде і при якому підрозділі ХДУ він працює.</p>'
      '<p>ЗАМІНІТЬ: основний текст. Абзаци до 5–6 речень, підзаголовки h2 і h3 по порядку, без пропусків рівнів.</p></div>'
      '<div class="module"><h2 id="team">Команда</h2><ul class="person-list">'
      +''.join(f'<li class="person-card"><img src="img/portrait.svg" alt="" width="132" height="132" loading="lazy"><div class="person-card__name">{n}</div><div class="person-card__role">{r}</div><div class="person-card__contacts">ЗАМІНІТЬ: службова пошта @ksu.ks.ua</div></li>' for n,r in [('Прізвище Ім\'я','Керівник проєкту, посада'),('Прізвище Ім\'я','Студент, група, роль у проєкті')])+
      '</ul></div>'
      '<div class="module"><h2 id="docs">Документи</h2><ul class="doc-list"><li><a href="#docs">Положення про проєкт</a><span class="doc-meta">PDF, 240 КБ</span></li><li><a href="#docs">Звіт за 2026 рік</a><span class="doc-meta">PDF, 1,2 МБ</span></li></ul></div>'
      '<div class="module"><h2 id="faq">Питання і відповіді</h2><div class="ksu-faq"><details><summary>Хто може долучитися?</summary><p>ЗАМІНІТЬ: відповідь у 1–3 речення.</p></details><details><summary>Скільки це коштує?</summary><p>ЗАМІНІТЬ: відповідь у 1–3 речення.</p></details></div></div>'))
    W('news.html',layout('news.html','Новини','Новини проєкту.',
      '<div class="module"><h1>Новини</h1><p class="lead">Новини проєкту від найновіших. Групуйте їх за місяцями.</p></div><div class="module"><h2>Грудень 2026</h2><div class="news-list">'+N1+N2+'</div><h2>Листопад 2026</h2><div class="news-list">'+N3+'</div></div>'))
    W('contacts.html',layout('contacts.html','Контакти','Як зв\'язатися з командою проєкту.',
      '<div class="module"><h1>Контакти</h1><div class="grid-2"><ul class="contact-list"><li><b>Адреса</b>ЗАМІНІТЬ: адреса підрозділу ХДУ</li><li><b>Пошта</b>ЗАМІНІТЬ: пошта проєкту @ksu.ks.ua</li><li><b>Години роботи</b>Пн–Пт, 9:00–16:00</li></ul>'
      '<div><h2 style="margin-top:0">Написати нам</h2><p>Для звернень використовуйте Google Форму з посиланням на <a href="https://kspu.edu/privacy-policy" rel="noopener">політику конфіденційності ХДУ</a>, а не власну форму зі збором даних.</p><p><a class="btn-cta" href="#a11y">Кнопка на вашу Google Форму</a></p></div></div></div>'
      '<div class="module"><h2 id="a11y">Доступність</h2><p>Сайт зроблено за вимогами WCAG 2.1 рівня AA. Якщо щось не працює з клавіатури або з програмою зчитування екрана, напишіть нам.</p></div>'))
    W('404.html',layout('404.html','Сторінку не знайдено','Сторінку не знайдено.',
      '<div class="module"><h1>Сторінку не знайдено</h1><p class="lead">Можливо, адресу змінили або в посиланні помилка.</p><div class="actions"><a class="btn-cta" href="index.html">На головну</a><a class="btn-outline-light" href="https://kspu.edu/" rel="noopener">Сайт ХДУ</a></div></div>',crumb=False))
    W('README.md',README)
    # архів для завантаження: усе в теці ksu-starter/
    zp=os.path.join(OUT,'ksu-starter.zip')
    with zipfile.ZipFile(zp,'w',zipfile.ZIP_DEFLATED) as z:
        for dp,_,fs in os.walk(OUT):
            for f in sorted(fs):
                if f=='ksu-starter.zip':continue
                full=os.path.join(dp,f);z.write(full,os.path.join('ksu-starter',os.path.relpath(full,OUT)))
    return sorted(os.path.relpath(os.path.join(dp,f),OUT) for dp,_,fs in os.walk(OUT) for f in fs)

README='''# Стартовий шаблон «Сайт у стилі ХДУ»

Готовий статичний сайт на HTML і CSS для студентського проєкту, конференції,
гуртка чи лабораторії Херсонського державного університету.
Оформлення повторює kspu.edu: ті самі кольори (токени), шрифти, шапка, меню і футер.

Повна інструкція: розділ «Свій сайт» у Стайлгайді ХДУ.

## Що всередині

| Файл | Що це | Чи змінювати |
|---|---|---|
| index.html, about.html, news.html, contacts.html, 404.html | Сторінки сайту | Так, замініть усі тексти з позначкою «ЗАМІНІТЬ» |
| css/ksu-tokens.css | Кольори, радіуси, тіні, шрифти kspu.edu | Ні |
| css/ksu-fonts.css | Підключення шрифтів Montserrat і Inter | Ні |
| css/ksu-base.css | Базові стилі, шапка, меню, футер | Ні |
| css/ksu-components.css | Компоненти kspu.edu (новини, картки людей, документи, акордеон, кнопки) | Ні |
| css/site.css | Ваші власні стилі | Так |
| js/ksu-nav.js | Мобільне меню, підменю, кнопка «Нагору» | Ні |
| img/logo-main-color.webp | Емблема ХДУ | Ні |
| fonts/ | Файли шрифтів і ліцензії SIL OFL 1.1 | Ні |

## Як запустити

1. Розпакуйте архів.
2. Відкрийте папку в терміналі і виконайте `python -m http.server 8000`.
3. Відкрийте в браузері http://localhost:8000/.

## Як опублікувати

Завантажте вміст папки в репозиторій GitHub і увімкніть GitHub Pages
(Settings → Pages → Deploy from a branch → main → / (root)).
Покрокова інструкція в розділі «Свій сайт» Стайлгайду ХДУ.
'''

if __name__=='__main__':
    print(build())
