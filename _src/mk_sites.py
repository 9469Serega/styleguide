"""Макети сайтів підрозділів ХДУ (пункт 1 розширення 2026-12).
Збирає ../examples/<сайт>/*.html і спільні ресурси ../mockups/_assets/.
Макети зібрані тільки з компонентів гайда: офіційних класів kspu.edu (kspu-official.css через ksu-components.css)
і нових компонентів розширення (ksu-ext.css). Тексти і дані умовні."""
import os, shutil, html
from starter import soc, _css
import starter
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(HERE);OUT=os.path.join(ROOT,'examples')
e=html.escape

MK_CSS='''/* Макети сайтів підрозділів ХДУ: розкладка секцій. Кольори, радіуси і тіні тільки з токенів. */
.mk-hero{position:relative;border-radius:var(--shape-lg);padding:clamp(1.5rem,4vw,3rem);margin:0 0 1.5rem;color:#fff;background:linear-gradient(135deg,var(--brand-navy),var(--primary) 60%,var(--brand-academic));overflow:hidden}
.mk-hero h1{color:#fff;font-size:clamp(1.6rem,1.1rem + 2vw,2.6rem);line-height:1.15;margin:.25rem 0 .75rem;max-width:22ch}
.mk-hero p{max-width:60ch;color:var(--brand-ice);font-size:1.02rem;line-height:1.55;margin:0 0 1.1rem}
.mk-hero .mk-kicker{color:var(--cta);font-weight:700;font-size:.78rem;letter-spacing:.08em;text-transform:uppercase;margin:0}
.mk-hero .btn-outline-light{color:#fff;border-color:rgba(255,255,255,.6)}
.mk-hero__emblem{position:absolute;right:clamp(1rem,4vw,3rem);top:50%;transform:translateY(-50%);width:clamp(90px,14vw,170px);opacity:.95;background:#fff;border-radius:50%;padding:6px}
@container (max-width:760px){.mk-hero__emblem{display:none}}
.mk-sec{margin:0 0 1.5rem}
.mk-sec__head{display:flex;flex-wrap:wrap;align-items:baseline;justify-content:space-between;gap:.5rem 1rem;margin:0 0 1rem}
.mk-sec__head h2{margin:0;font-size:var(--fs-h2)}
.mk-sec__head a{font-weight:600;font-size:.9rem}
.mk-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,16rem),1fr));gap:1rem}
.mk-card{display:flex;flex-direction:column;gap:.4rem;padding:1.1rem;border:1px solid var(--outline-variant);border-radius:var(--shape-md);background:var(--surface-container-lowest)}
.mk-card h3{margin:0;font-size:1.05rem}
.mk-card p{margin:0;color:var(--on-surface-variant);font-size:.9rem}
.mk-card .mk-meta{font-size:.78rem;font-weight:600;color:var(--tertiary);text-transform:uppercase;letter-spacing:.04em}
.mk-stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,10rem),1fr));gap:1rem;margin:0 0 1.5rem;padding:0;list-style:none}
.mk-stats li{padding:1rem 1.1rem;border-radius:var(--shape-md);background:var(--primary-container);color:var(--on-primary-container)}
.mk-stats b{display:block;font-size:1.9rem;line-height:1.1;color:var(--primary)}
.mk-two{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1fr);gap:1.25rem;align-items:start}
@container (max-width:900px){.mk-two{grid-template-columns:1fr}}
.mk-partners{display:flex;flex-wrap:wrap;gap:.75rem}
.mk-partners span{display:grid;place-items:center;min-width:8.5rem;height:3.5rem;padding:0 1rem;border:1px dashed var(--outline-variant);border-radius:var(--shape-sm);color:var(--on-surface-variant);font-weight:600;font-size:.85rem;background:var(--surface-container-lowest)}
.mk-cta{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:1rem;padding:1.25rem 1.5rem;border-radius:var(--shape-md);background:var(--tertiary-container);color:var(--on-tertiary-container)}
.mk-cta h2{margin:0;font-size:1.25rem;color:inherit}
.mk-note{font-size:.78rem;color:var(--on-surface-variant);text-align:center;margin:1rem 0 0}
/* підписи блоків для гайда: ?pins у адресі */
.mk-show [data-mk]{position:relative;outline:2px dashed var(--cta);outline-offset:4px}
.mk-show [data-mk]::before{content:attr(data-mk);position:absolute;left:6px;top:6px;z-index:5;display:grid;place-items:center;width:30px;height:30px;border-radius:50%;background:var(--cta);color:var(--on-cta);font:700 14px/1 var(--font);box-shadow:var(--elevation-2)}
'''
MK_JS='if(/[?&]pins/.test(location.search))document.documentElement.classList.add("mk-show");\n'

ICO_T=lambda n:f'<img src="../_assets/icons/{n}.svg" alt="" width="56" height="56">'

def layout(site,fn,title,desc,body,crumb=True):
    S=SITES[site];name=S['name'];small=S['small']
    t=title if fn=='index.html' else f'{title} — {name}'
    navh='<ul class="site-nav__list" id="main-menu">'+''.join(f'<li class="site-nav__item"><a href="{f}"{" class=site-nav__active aria-current=page" if f==fn else ""}>{n}</a></li>' for f,n in S['nav'])+'</ul>'
    cr=f'<nav class="breadcrumbs" aria-label="Хлібні крихти"><ol><li><a href="index.html">Головна</a></li><li aria-current="page">{title}</li></ol></nav>' if crumb and fn!='index.html' else ''
    foot_pages=''.join(f'<li><a href="{f}">{n}</a></li>' for f,n in S['nav'])
    return f'''<!DOCTYPE html>
<html lang="uk">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#1E3A8A">
<link rel="icon" href="../_assets/favicon.ico">
<link rel="stylesheet" href="../_assets/css/ksu-fonts.css">
<link rel="stylesheet" href="../_assets/css/ksu-tokens.css">
<link rel="stylesheet" href="../_assets/css/ksu-base.css">
<link rel="stylesheet" href="../_assets/css/ksu-components.css">
<link rel="stylesheet" href="../_assets/css/site.css">
<link rel="stylesheet" href="../_assets/css/ksu-ext.css">
<link rel="stylesheet" href="../_assets/css/mk.css">
<script>{MK_JS}</script>
</head>
<body>
<a class="skip-link" href="#main">Перейти до вмісту</a>
<nav class="utility-nav" aria-label="Службові посилання"><div class="utility-nav__inner"><div class="utility-nav__social" aria-label="Університет у соцмережах">{soc(15)}</div><span class="utility-nav__spacer"></span><a class="utility-nav__cta" href="https://kspu.edu/" rel="noopener"><svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M7 17 17 7"/><path d="M8 7h9v9"/></svg><span>Сайт ХДУ</span></a></div></nav>
<header class="site-header" data-mk="1">
 <a class="site-header__logo" href="index.html"><img src="../_assets/img/logo-main-color.webp" alt="Емблема ХДУ" width="60" height="60"><span class="site-header__wordmark"><strong>{name}</strong><small>{small}</small></span></a>
 <nav class="site-nav site-nav--inline" aria-label="Основне меню"><div class="site-nav__bar"><button type="button" class="site-nav__burger" aria-expanded="false" aria-controls="main-menu"><span class="site-nav__burger-lines" aria-hidden="true"><span></span><span></span><span></span></span>Меню</button>{navh}</div></nav>
</header>
<main id="main" class="site-main" tabindex="-1">
{cr}
{body}
<p class="mk-note">Макет зі Стайлгайду ХДУ. Тексти, імена і цифри умовні.</p>
</main>
<footer class="site-footer" data-mk="{S["foot_pin"]}">
 <div class="site-footer__grid">
  <div class="site-footer__col site-footer__brand"><div class="site-footer__logo"><img src="../_assets/img/logo-main-color.webp" alt="" width="60" height="60" loading="lazy"><span>Херсонський<br>державний університет</span></div><p class="site-footer__tagline">{e(S["tagline"])}</p></div>
  <div class="site-footer__col"><h2>Сторінки</h2><ul>{foot_pages}</ul></div>
  <div class="site-footer__col"><h2>Університет</h2><ul><li><a href="https://kspu.edu/" rel="noopener">Сайт ХДУ</a></li><li><a href="https://kspu.edu/About/structure" rel="noopener">Структура університету</a></li><li><a href="https://kspu.edu/About/Identity" rel="noopener">Фірмовий стиль</a></li></ul></div>
  <div class="site-footer__col"><h2>Контакти</h2><ul><li>{S["mail"]}</li><li>{S["addr"]}</li></ul></div>
 </div>
 <div class="site-footer__policies"><a href="https://kspu.edu/privacy-policy" rel="noopener">Політика конфіденційності ХДУ</a><a href="#main">Доступність</a></div>
 <div class="site-footer__bottombar"><span>© 2027 {name} · Херсонський державний університет</span><span class="site-footer__social">{soc(22)}</span></div>
</footer>
<button type="button" class="to-top" id="toTop" aria-label="Нагору" title="Нагору"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path d="m18 15-6-6-6 6"/></svg></button>
<script src="../_assets/js/ksu-nav.js"></script>
<script src="../_assets/js/ksu-ext.js"></script>
</body>
</html>
'''

P_='../_assets/img/'
def news(t,d,date,iso,img='photo-1.svg'):
    return f'<article class="news-item"><a class="news-item__thumb-link" href="#" tabindex="-1" aria-hidden="true"><img class="news-item__thumb" src="{P_}{img}" alt="" width="168" height="112" loading="lazy"></a><div class="news-item__body"><h3 class="news-item__title"><a href="#">{t}</a></h3><div class="news-item__description">{d}</div><div class="news-item__meta"><time datetime="{iso}">{date}</time></div></div></article>'
def person(n,r,b,mail):
    return f'<li class="person-card"><img src="{P_}portrait.svg" alt="Фото: {n}" width="132" height="132"><p class="person-card__name"><a href="#">{n}</a></p><p class="person-card__role">{r}</p><p class="person-card__bio">{b}</p><div class="person-card__contacts"><a href="mailto:{mail}">{mail}</a></div></li>'
def tiles(items):return '<div class="ksu-tiles">'+''.join(f'<a class="ksu-tiles__item" href="#">{ICO_T(i)}<span>{t}</span></a>' for i,t in items)+'</div>'
def sec(title,body,more=None,pin=None,id_=''):
    m=f'<a href="{more[0]}">{more[1]} →</a>' if more else ''
    p=f' data-mk="{pin}"' if pin else ''
    i=f' id="{id_}"' if id_ else ''
    return f'<section class="mk-sec"{p}{i}><div class="mk-sec__head"><h2>{title}</h2>{m}</div>{body}</section>'
def module(body,pin=None):
    p=f' data-mk="{pin}"' if pin else ''
    return f'<div class="module"{p}>{body}</div>'
def stats(items,pin=None):
    p=f' data-mk="{pin}"' if pin else ''
    return f'<ul class="mk-stats"{p}>'+''.join(f'<li><b>{a}</b>{b}</li>' for a,b in items)+'</ul>'
def hero(kicker,h1,p,btns,pin=2):
    return f'<section class="mk-hero" data-mk="{pin}"><p class="mk-kicker">{kicker}</p><h1>{h1}</h1><p>{p}</p><div class="actions">{btns}</div><img class="mk-hero__emblem" src="{P_}logo-main-color.webp" alt="" width="170" height="170"></section>'
def cards(items):return '<div class="mk-grid">'+''.join(f'<article class="mk-card"><span class="mk-meta">{m}</span><h3><a href="#">{t}</a></h3><p>{d}</p></article>' for m,t,d in items)+'</div>'
def progtabs(s,lv):
    out='<div class="ksu-tabs"><div role="tablist" aria-label="Рівень освіти">'
    for i,(n,items) in enumerate(lv):
        out+=f'<button role="tab" id="{s}t{i}" aria-controls="{s}p{i}" aria-selected="{"true" if i==0 else "false"}"{"" if i==0 else " tabindex=-1"}>{n}<span class="ksu-tabs__count">{len(items)}</span></button>'
    out+='</div>'
    for i,(n,items) in enumerate(lv):
        out+=f'<div role="tabpanel" id="{s}p{i}" aria-labelledby="{s}t{i}" tabindex="0"{"" if i==0 else " hidden"}>'+cards([(n,t,d) for t,d in items])+'</div>'
    return out+'</div>'
FAC_P=[('Бакалавр',[('Комп\'ютерні науки','Денна, заочна · 3 р. 10 міс.'),('Математика','Денна · 3 р. 10 міс.'),('Біологія','Денна · 3 р. 10 міс.'),('Хімія','Денна · 3 р. 10 міс.')]),('Магістр',[('Інженерія програмного забезпечення','Денна · 1 р. 4 міс.'),('Біологія людини','Денна, заочна · 1 р. 4 міс.'),('Прикладна математика','Денна · 1 р. 4 міс.')]),('Доктор філософії',[('Комп\'ютерні науки','Денна · 4 роки')])]
DEP_P=[('Бакалавр',[('Комп\'ютерні науки','Розробка, дані, тестування · 3 р. 10 міс.')]),('Магістр',[('Інженерія програмного забезпечення','Архітектура систем · 1 р. 4 міс.'),('Науки про дані','Машинне навчання · 1 р. 4 міс.')]),('Доктор філософії',[('Комп\'ютерні науки','Наукова програма · 4 роки')])]
def faq(items):return '<div class="ksu-faq">'+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in items)+'</div>'

import c17
def strip(h):return h.replace('@@img/','../_assets/img/').replace('@@','#')

SITES={
'faculty':dict(name='Факультет цифрових технологій',small='Херсонський державний університет',tagline='Факультет цифрових технологій, природничих наук та математики ХДУ: освіта, наука і цифрові сервіси для півдня України.',mail='fdt@ksu.ks.ua',addr='вул. Університетська, 27, Херсон',foot_pin=9,
  nav=[('index.html','Головна'),('departments.html','Кафедри'),('index.html#programs','Вступ'),('index.html#news','Новини'),('departments.html#dean','Деканат')]),
'department':dict(name='Кафедра комп\'ютерних наук',small='Херсонський державний університет · Факультет цифрових технологій',tagline='Кафедра комп\'ютерних наук ХДУ готує розробників і аналітиків даних.',mail='cs@ksu.ks.ua',addr='Корпус 1, ауд. 214',foot_pin=9,
  nav=[('index.html','Про кафедру'),('staff.html','Викладачі'),('index.html#programs','Освітні програми'),('index.html#news','Новини'),('staff.html#consult','Консультації')]),
'lab':dict(name='Лабораторія відкритих даних',small='Херсонський державний університет · Науковий центр',tagline='Лабораторія відкритих даних ХДУ досліджує освіту і громади за допомогою даних.',mail='lab@ksu.ks.ua',addr='Корпус 2, ауд. 318',foot_pin=8,
  nav=[('index.html','Головна'),('projects.html','Проєкти'),('index.html#team','Команда'),('index.html#pubs','Публікації'),('index.html#join','Долучитися')]),
'conference':dict(name='Цифрові технології в освіті 2027',small='Науково-практична конференція · ХДУ',tagline='Щорічна науково-практична конференція Херсонського державного університету.',mail='conf@ksu.ks.ua',addr='Онлайн і в кампусі ХДУ',foot_pin=9,
  nav=[('index.html','Про конференцію'),('program.html','Програма'),('index.html#speakers','Спікери'),('index.html#register','Реєстрація'),('index.html#venue','Як дістатися')]),
'student':dict(name='Студентський парламент',small='Херсонський державний університет',tagline='Студентський парламент ХДУ: голос студентів в університеті.',mail='parliament@ksu.ks.ua',addr='Корпус 1, ауд. 105',foot_pin=8,
  nav=[('index.html','Головна'),('index.html#initiatives','Ініціативи'),('index.html#events','Події'),('join.html','Долучитися'),('index.html#contacts','Контакти')]),
'admission':dict(name='Вступ до ХДУ 2027',small='Приймальна комісія · Херсонський державний університет',tagline='Приймальна комісія Херсонського державного університету: вступ на бакалаврат, магістратуру і PhD.',mail='vstup@ksu.ks.ua',addr='вул. Університетська, 27, ауд. 101',foot_pin=10,
  nav=[('index.html','Вступ 2027'),('index.html#programs','Програми'),('index.html#steps','Етапи'),('index.html#faq','Питання'),('index.html#contacts','Контакти')]),
}

def pages():
    P={}
    # ---------- факультет ----------
    P[('faculty','index.html')]=('Факультет цифрових технологій','Головна сторінка факультету',
      hero('Херсонський державний університет','Факультет цифрових технологій, природничих наук та математики','Готуємо програмістів, аналітиків, біологів і математиків. Навчаємося онлайн і в кампусі в Івано-Франківську.','<a class="btn-cta" href="#programs">Обрати програму</a><a class="btn-outline-light" href="departments.html">Кафедри факультету</a>')+
      stats([('14','освітніх програм'),('1 280','студентів'),('5','кафедр'),('1917','рік заснування ХДУ')],3)+
      sec('Швидкі посилання',tiles([('school','Освітні програми'),('calendar','Розклад'),('books','Бібліотека'),('news','Новини')]),pin=4)+
      sec('Освітні програми',progtabs('fac',FAC_P),('#programs','Усі програми'),pin=5,id_='programs')+
      '<div class="mk-two">'+sec('Новини',news('Студенти факультету посіли друге місце на хакатоні EdTech 2027','Команда третього курсу розробила застосунок для підготовки до НМТ.','14 березня 2027','2027-03-14')+news('Відкрито набір у гурток з машинного навчання','Заняття щочетверга онлайн, для студентів 1–3 курсів.','10 березня 2027','2027-03-10','photo-2.svg')+news('Кафедра біології отримала грант на дослідження степових екосистем','Проєкт триватиме два роки, долучаться магістри.','3 березня 2027','2027-03-03','photo-3.svg'),('#','Архів новин'),pin=6,id_='news')+
      '<div>'+sec('Подія',strip(c17.countdown('fac')).replace('Прийом заяв на магістратуру до 31 липня 2027, 18:00','Конференція «Цифрові технології в освіті»: реєстрація до 1 травня 2027, 18:00').replace('2027-07-31T18:00:00+03:00','2027-05-01T18:00:00+03:00').replace('Подати заявку','Зареєструватися'),pin=7)+sec('Декан','<ul class="person-list">'+person('Олена Коваль','Деканка факультету, кандидатка педагогічних наук','Викладає бази даних і вебтехнології.','dean.fdt@ksu.ks.ua')+'</ul>',pin=8)+'</div></div>')
    P[('faculty','departments.html')]=('Кафедри','Кафедри і деканат факультету',
      '<h1>Кафедри факультету</h1><p class="lead">П\'ять кафедр факультету відповідають за освітні програми і наукові напрями.</p>'+
      sec('Кафедри',cards([('Кафедра','Комп\'ютерних наук','Бакалавр, магістр, PhD · 12 викладачів'),('Кафедра','Математики і статистики','Бакалавр, магістр · 9 викладачів'),('Кафедра','Біології людини','Бакалавр, магістр · 8 викладачів'),('Кафедра','Хімії і фармації','Бакалавр · 7 викладачів'),('Кафедра','Фізики і астрономії','Бакалавр, магістр · 6 викладачів')]),pin=2)+
      sec('Деканат','<ul class="person-list">'+person('Олена Коваль','Деканка','Відповідає за освітній процес і розвиток факультету.','dean.fdt@ksu.ks.ua')+person('Андрій Мельник','Заступник декана з навчальної роботи','Розклад, сесія, індивідуальні плани.','deputy.fdt@ksu.ks.ua')+'</ul>',pin=3,id_='dean')+
      sec('Документи факультету','<ul class="doc-list"><li><a href="#">Положення про факультет</a><span class="doc-meta">PDF · 420 КБ</span></li><li><a href="#">План роботи на 2026/27 навчальний рік</a><span class="doc-meta">PDF · 1,1 МБ</span></li></ul>',pin=4)+
      sec('Як дістатися',strip(c17.campus('fac')),pin=5))
    # ---------- кафедра ----------
    P[('department','index.html')]=('Кафедра комп\'ютерних наук','Головна сторінка кафедри',
      hero('Факультет цифрових технологій','Кафедра комп\'ютерних наук','Готуємо розробників і аналітиків даних, які роблять цифрові сервіси для освіти, бізнесу і громад.','<a class="btn-cta" href="#programs">Освітні програми</a><a class="btn-outline-light" href="staff.html">Викладачі</a>')+
      stats([('3','освітні програми'),('420','студентів'),('12','викладачів'),('5','практиків з IT')],3)+
      sec('Освітні програми',progtabs('dep',DEP_P),pin=4,id_='programs')+
      '<div class="mk-two">'+sec('Новини кафедри',news('Студенти кафедри посіли друге місце на хакатоні EdTech 2027','Застосунок для підготовки до НМТ відзначили за доступність.','14 березня 2027','2027-03-14')+news('Гостьова лекція від інженерів з українського IT','Тема: як потрапити на першу стажировку.','5 березня 2027','2027-03-05','photo-2.svg'),('#','Усі новини'),pin=5,id_='news')+
      sec('Завідувач','<ul class="person-list">'+person('Андрій Мельник','Завідувач кафедри, доктор технічних наук, професор','Досліджує розподілені системи.','cs.head@ksu.ks.ua')+'</ul>',pin=6)+'</div>'+
      sec('Відгуки випускників',strip(c17.testi('dep')),pin=7)+
      sec('Історія кафедри',strip(c17.history('dep',True)).replace('Заснування Херсонського учительського інституту','Перші курси програмування в університеті').replace('1917','1987').replace('1962','1999').replace('Реорганізація в педагогічний інститут','Створено кафедру інформатики').replace('2002','2016').replace('Статус Херсонського державного університету','Перейменування на кафедру комп\'ютерних наук'),pin=8))
    P[('department','staff.html')]=('Викладачі','Склад кафедри і консультації',
      '<h1>Викладачі кафедри</h1><p class="lead">12 викладачів, з них 5 практиків з IT-компаній.</p>'+
      sec('Склад','<ul class="person-list">'+person('Андрій Мельник','Завідувач кафедри, професор','Розподілені системи, хмарні сервіси.','a.melnyk@ksu.ks.ua')+person('Олена Коваль','Доцентка','Бази даних, вебтехнології, доступність.','o.koval@ksu.ks.ua')+person('Ірина Бондар','Старша викладачка','Алгоритми і структури даних.','i.bondar@ksu.ks.ua')+'</ul>',pin=2)+
      sec('Консультації',strip(c17.sched('dep')),pin=3,id_='consult')+
      sec('Порожній розділ',strip(c17.empty('dep','first')).replace('Документів поки немає','Відкритих вакансій зараз немає').replace('Тут з\'являться положення і накази кафедри. Перший документ додає відповідальний за сайт.','Слідкуйте за оголошеннями: конкурс на посади оголошують навесні.'),pin=4))
    # ---------- лабораторія ----------
    P[('lab','index.html')]=('Лабораторія відкритих даних','Науковий центр ХДУ',
      hero('Науковий центр ХДУ','Лабораторія відкритих даних','Збираємо, чистимо і пояснюємо дані про освіту та громади півдня України. Студенти працюють разом з дослідниками.','<a class="btn-cta" href="projects.html">Наші проєкти</a><a class="btn-outline-light" href="#join">Долучитися</a>')+
      stats([('18','проєктів'),('9','відкритих наборів даних'),('24','студенти в команді'),('31','публікація')],3)+
      sec('Проєкти','<div><ul class="ksu-chips" aria-label="Фільтр проєктів" data-ksu-filter="#lab-p"><li><button type="button" class="ksu-chip" data-tag="all" aria-pressed="true">Усі</button></li><li><button type="button" class="ksu-chip" data-tag="edu" aria-pressed="false">Освіта</button></li><li><button type="button" class="ksu-chip" data-tag="city" aria-pressed="false">Громади</button></li><li><button type="button" class="ksu-chip" data-tag="eco" aria-pressed="false">Екологія</button></li></ul><p class="ksu-chips__result" aria-live="polite"></p><div class="mk-grid" id="lab-p">'+''.join(f'<article class="mk-card ksu-filter-item" data-tags="{tg}"><span class="mk-meta">{m}</span><h3><a href="#">{t}</a></h3><p>{d}</p></article>' for tg,m,t,d in [('edu','Освіта','Мапа шкіл, що навчають онлайн','Відкриті дані МОН у зрозумілій мапі.'),('city','Громади','Бюджети громад Херсонщини','Як змінилися видатки після деокупації.'),('eco','Екологія','Каховське водосховище: супутникові дані','Зміни берегової лінії 2023–2027.'),('edu','Освіта','Цифрові сліди студентів','Як студенти користуються Moodle.')])+'</div></div>',('projects.html','Усі проєкти'),pin=4)+
      sec('Команда',strip(c17.speakers('lab')),pin=5,id_='team')+
      sec('Публікації','<div class="media-list"><div class="media-row"><img class="media-row__img" src="'+P_+'photo-2.svg" width="96" height="96" alt=""><div class="media-row__body"><p><a href="#">Open educational data in wartime Ukraine</a></p><p>Стаття, Journal of Example Studies, 2026</p></div></div><div class="media-row"><img class="media-row__img" src="'+P_+'photo-3.svg" width="96" height="96" alt=""><div class="media-row__body"><p><a href="#">Відкриті дані громад: посібник для студентів</a></p><p>Навчальний посібник, PDF, 2,4 МБ</p></div></div></div>',pin=6,id_='pubs')+
      sec('Долучитися','<div class="mk-cta"><h2>Набір студентів на весняний семестр</h2><a class="btn-cta" href="#">Подати заявку до 1 квітня</a></div>',pin=7,id_='join'))
    P[('lab','projects.html')]=('Проєкти','Усі проєкти лабораторії',
      '<h1>Проєкти лабораторії</h1><p class="lead">18 проєктів з відкритими даними. Фільтр показує проєкти за темою.</p>'+
      sec('Фільтр',strip(c17.chips('lab2')),pin=2)+
      sec('Нічого не знайдено',strip(c17.empty('lab')).replace('«Наука»','«Екологія»'),pin=3))
    # ---------- конференція ----------
    P[('conference','index.html')]=('Цифрові технології в освіті 2027','Науково-практична конференція ХДУ',
      hero('15–16 травня 2027 · онлайн і в кампусі','Цифрові технології в освіті 2027','Щорічна конференція для викладачів, аспірантів і студентів. Пленарне засідання, 4 секції і майстер-клас зі створення доступних курсів.','<a class="btn-cta" href="#register">Зареєструватися</a><a class="btn-outline-light" href="program.html">Програма</a>')+
      '<div data-mk="3">'+strip(c17.countdown('conf')).replace('Прийом заяв на магістратуру до 31 липня 2027, 18:00','Реєстрація учасників до 1 травня 2027, 18:00').replace('2027-07-31T18:00:00+03:00','2027-05-01T18:00:00+03:00').replace('Подати заявку','Зареєструватися')+'</div><br>'+
      sec('Спікери',strip(c17.speakers('conf')),pin=4,id_='speakers')+
      sec('Програма',strip(c17.program('conf')),('program.html','Повна програма'),pin=5)+
      '<div class="mk-two">'+sec('Реєстрація',strip(c17.regform('conf')),pin=6,id_='register')+sec('Як дістатися',strip(c17.campus('conf')).replace('ksu-campus"','ksu-campus" style="grid-template-columns:1fr"'),pin=7,id_='venue')+'</div>'+
      sec('Партнери','<div class="mk-partners"><span>Партнер 1</span><span>Партнер 2</span><span>Партнер 3</span><span>Партнер 4</span></div>',pin=8))
    P[('conference','program.html')]=('Програма','Програма конференції по днях',
      '<h1>Програма конференції</h1><p class="lead">Час київський. Трансляції всіх секцій на YouTube-каналі ХДУ.</p>'+
      sec('Програма по днях','<div class="ksu-tabs"><div role="tablist" aria-label="Дні конференції"><button role="tab" id="pd1" aria-controls="pp1" aria-selected="true">15 травня</button><button role="tab" id="pd2" aria-controls="pp2" aria-selected="false" tabindex="-1">16 травня</button></div><div role="tabpanel" id="pp1" aria-labelledby="pd1" tabindex="0">'+strip(c17.program('cp1',now=True))+'</div><div role="tabpanel" id="pp2" aria-labelledby="pd2" tabindex="0" hidden>'+strip(c17.program('cp2')).replace('День 1 · 15 травня 2027, четвер','День 2 · 16 травня 2027, п\'ятниця')+'</div></div>',pin=2))
    # ---------- студпарламент ----------
    P[('student','index.html')]=('Студентський парламент','Студентське самоврядування ХДУ',
      hero('Студентське самоврядування','Студентський парламент ХДУ','Представляємо студентів у вченій раді, проводимо події і допомагаємо новим студентам освоїтися, навіть якщо ви навчаєтесь онлайн з іншого міста.','<a class="btn-cta" href="join.html">Долучитися</a><a class="btn-outline-light" href="#initiatives">Наші ініціативи</a>')+
      sec('Ініціативи',cards([('Адаптація','Наставники для першокурсників','Старші студенти допомагають з розкладом, Moodle і гуртожитком.'),('Онлайн','Студентський клуб у Discord','Зустрічі для тих, хто навчається з різних міст і країн.'),('Волонтерство','Збори для херсонців','Збір речей і коштів разом з волонтерським центром ХДУ.')]),pin=2,id_='initiatives')+
      sec('Як долучитися',strip(c17.stepper('st',1)).replace('Реєстрація кабінету','Заповнити анкету').replace('до 1 липня','5 хвилин').replace('Подання заяви','Співбесіда').replace('1–31 липня','онлайн, 15 хвилин').replace('Вступні іспити','Випробувальний місяць').replace('1–15 серпня','участь у 2 подіях').replace('Рейтинг і зарахування','Голосування на зборах').replace('до 25 серпня','раз на місяць'),pin=3)+
      sec('Події',news('Студентські збори: звіт за семестр','Онлайн, у четвер о 18:00. Питання можна надіслати заздалегідь.','20 березня 2027','2027-03-20')+news('Квест для першокурсників кампусом','Команди по 5 людей, призи від партнерів.','2 березня 2027','2027-03-02','photo-3.svg'),('#','Усі події'),pin=4,id_='events')+
      sec('Нам пишуть',strip(c17.testi('st')),pin=5)+
      sec('Контакти','<div class="mk-two"><div class="module"><ul class="contact-list" style="list-style:none;margin:0;padding:0"><li><b>Пошта</b>parliament@ksu.ks.ua</li><li><b>Кабінет</b>Корпус 1, ауд. 105, пн–пт 12:00–16:00</li><li><b>Telegram</b>@ksu_parliament</li></ul></div><div class="module"><b>Голова парламенту</b><p>Марія Іваненко, студентка 3 курсу</p></div></div>',pin=6,id_='contacts'))
    P[('student','join.html')]=('Долучитися','Анкета для нових членів парламенту',
      '<h1>Долучитися до парламенту</h1><p class="lead">Заповніть анкету. Ми напишемо вам протягом тижня.</p>'+
      sec('Етапи',strip(c17.stepper('j',0)).replace('Реєстрація кабінету','Заповнити анкету').replace('Подання заяви','Співбесіда').replace('Вступні іспити','Випробувальний місяць').replace('Рейтинг і зарахування','Голосування на зборах'),pin=2)+
      sec('Анкета',strip(c17.regform('join')).replace('Реєстрація учасника','Анкета').replace('Установа','Факультет і курс').replace('Формат участі','Як вам зручніше').replace('Зареєструватися','Надіслати анкету'),pin=3))
    # ---------- вступ ----------
    P[('admission','index.html')]=('Вступ до ХДУ 2027','Лендинг вступної кампанії',
      hero('Вступна кампанія 2027','Університет там, де ти є','Навчайся в Херсонському державному університеті онлайн з будь-якого міста або в кампусі в Івано-Франківську. 46 освітніх програм бакалаврату і магістратури.','<a class="btn-cta" href="#programs">Обрати програму</a><a class="btn-outline-light" href="#steps">Як вступити</a>')+
      '<div data-mk="3">'+strip(c17.countdown('adm'))+'</div><br>'+
      sec('Етапи вступу',strip(c17.stepper('adm',1)),pin=4,id_='steps')+
      sec('Освітні програми','<div><ul class="ksu-chips" aria-label="Галузі" data-ksu-filter="#adm-p"><li><button type="button" class="ksu-chip" data-tag="all" aria-pressed="true">Усі</button></li><li><button type="button" class="ksu-chip" data-tag="it" aria-pressed="false">IT</button></li><li><button type="button" class="ksu-chip" data-tag="ped" aria-pressed="false">Педагогіка</button></li><li><button type="button" class="ksu-chip" data-tag="hum" aria-pressed="false">Гуманітарні</button></li><li><button type="button" class="ksu-chip" data-tag="nat" aria-pressed="false">Природничі</button></li></ul><p class="ksu-chips__result" aria-live="polite"></p><div class="mk-grid" id="adm-p">'+''.join(f'<article class="mk-card ksu-filter-item" data-tags="{tg}"><span class="mk-meta">{m}</span><h3><a href="#">{t}</a></h3><p>{d}</p></article>' for tg,m,t,d in [('it','Бакалавр','Комп\'ютерні науки','НМТ: українська, математика, історія або англійська'),('ped','Бакалавр','Початкова освіта','НМТ: українська, математика, історія'),('hum','Бакалавр','Журналістика','НМТ: українська, історія, англійська'),('nat','Бакалавр','Біологія','НМТ: українська, математика, біологія'),('it','Магістр','Інженерія програмного забезпечення','ЄВІ та фаховий іспит')])+'</div></div>',pin=5,id_='programs')+
      sec('Студенти про ХДУ',strip(c17.testi('adm')),pin=6)+
      '<div class="mk-two">'+sec('Часті питання',faq([('Чи можна навчатися повністю онлайн?','Так, більшість програм доступні онлайн, сесія теж онлайн.'),('Чи є гуртожиток?','Так, у кампусі в Івано-Франківську. Заяви до 25 серпня.'),('Скільки коштує контракт?','Вартість залежить від програми, див. таблицю цін.')]),pin=7,id_='faq')+sec('Приймальна комісія','<div class="module" id="contacts"><ul class="contact-list" style="list-style:none;margin:0;padding:0"><li><b>Гаряча лінія</b>+380 00 000 00 00</li><li><b>Пошта</b>vstup@ksu.ks.ua</li><li><b>Графік</b>пн–пт 9:00–17:00, сб 9:00–13:00</li></ul></div>',pin=8)+'</div>'+
      '<div data-mk="9" class="mk-cta"><h2>Готові вступати?</h2><a class="btn-cta" href="#">Подати заяву онлайн</a></div>')
    return P

def build():
    if os.path.exists(OUT):shutil.rmtree(OUT)
    A=os.path.join(OUT,'_assets')
    shutil.copytree(os.path.join(ROOT,'starter','css'),os.path.join(A,'css'))
    shutil.copytree(os.path.join(ROOT,'starter','fonts'),os.path.join(A,'fonts'))
    shutil.copytree(os.path.join(ROOT,'starter','img'),os.path.join(A,'img'))
    shutil.copytree(os.path.join(ROOT,'starter','js'),os.path.join(A,'js'))
    os.makedirs(os.path.join(A,'icons'))
    for f in os.listdir(os.path.join(ROOT,'icons','tiles')):shutil.copy(os.path.join(ROOT,'icons','tiles',f),os.path.join(A,'icons',f))
    shutil.copy(os.path.join(ROOT,'starter','favicon.ico'),A)
    shutil.copy(os.path.join(ROOT,'ksu-ext.css'),os.path.join(A,'css'))
    shutil.copy(os.path.join(ROOT,'ksu-ext.js'),os.path.join(A,'js'))
    open(os.path.join(A,'css','mk.css'),'w',encoding='utf-8').write(MK_CSS)
    n=0
    for (site,fn),(t,d,body) in pages().items():
        os.makedirs(os.path.join(OUT,site),exist_ok=True)
        open(os.path.join(OUT,site,fn),'w',encoding='utf-8').write(layout(site,fn,t,d,body));n+=1
    return n
if __name__=='__main__':print(build())
