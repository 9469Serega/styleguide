"""Розширення 2026-12, пункт 6: інтерактивні інструменти (генератор обкладинок, перевірка контрасту, конструктор сторінки).
Поведінка в ../tools/ksu-tools.js (пише цей модуль)."""
import os, json, html as H
from c_lib import *
from c9 import facts
import c17, mk_sites
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(HERE)
SL={'tools':'tools','tool-cover':'cover-generator','tool-contrast':'contrast-checker','tool-page-builder':'page-builder'}
ITEMS=('tools',['tool-cover','tool-contrast','tool-page-builder'])
JS='<script src="@@tools/ksu-tools.js" defer></script>'

# ---------- палітра і контраст ----------
PAL=[('--primary','Основний синій сайту','#1E3A8A','sg'),('--brand-navy','Темно-синій брендбука','#16315C','bb'),('--brand-academic','Академічна синь','#005395','bb'),('--brand-blue','Синій брендбука','#0266B1','bb'),('--brand-sky','Небесний','#66B6E7','bb'),('--brand-mist','Туманний','#92BCE4','bb'),('--brand-ice','Крижаний','#C7E0F4','bb'),('--cta','Помаранчевий акцент','#F59E0B','sg'),('--tertiary','Бурштиновий текст','#B45309','sg'),('--on-surface','Текст','#1E293B','sg'),('--on-surface-variant','Другорядний текст','#475569','sg'),('--outline','Рамка поля','#64748B','sg'),('--brand-gray','Сірий брендбука','#8E8F91','bb'),('--surface','Фон сторінки','#F8FAFC','sg'),('--surface-container-lowest','Білий','#FFFFFF','sg'),('--primary-container','Світло-синій фон','#DBEAFE','sg'),('--tertiary-container','Світло-жовтий фон','#FEF3C7','sg'),('--error','Помилка','#BA1A1A','sg')]
def lum(h):
    r,g,b=[int(h[i:i+2],16)/255 for i in (1,3,5)]
    f=lambda c:c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4
    return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b)
def ratio(a,b):
    la,lb=sorted([lum(a),lum(b)],reverse=True);return (la+0.05)/(lb+0.05)
def verdict(r):
    return 'AAA' if r>=7 else 'AA' if r>=4.5 else 'AA великий' if r>=3 else 'Ні'
FG=['#1E293B','#1E3A8A','#475569','#B45309','#FFFFFF','#F59E0B','#C7E0F4']
BG=['#FFFFFF','#F8FAFC','#DBEAFE','#FEF3C7','#1E3A8A','#16315C','#005395','#0266B1','#F59E0B']
NAME={h:n for n,_,h,_ in PAL}
def pairs_table():
    rows=[]
    for bg in BG:
        for fg in FG:
            if fg==bg:continue
            r=ratio(fg,bg);v=verdict(r)
            if v=='Ні':continue
            rows.append((r,f'<span style="display:inline-block;padding:2px 10px;border-radius:6px;background:{bg};color:{fg};border:1px solid var(--outline-variant);font-weight:600">Текст Аа</span>',f'<code>{NAME.get(fg,fg)}</code> {fg}',f'<code>{NAME.get(bg,bg)}</code> {bg}',f'{r:.2f}:1',v))
    rows.sort(key=lambda x:-x[0])
    return table(['Приклад','Текст','Фон','Контраст','WCAG'],[list(x[1:]) for x in rows])

# ---------- конструктор: блоки ----------
def S(h):return mk_sites.strip(h).replace('../_assets/img/','@@img/').replace('../_assets/icons/','@@icons/tiles/')
BLOCKS=[
('hero','Банер першого екрана',mk_sites.hero('Херсонський державний університет','Назва вашого підрозділу','Одне речення: що ви робите і для кого.','<a class="btn-cta" href="#">Головна дія</a><a class="btn-outline-light" href="#">Друга дія</a>',pin='')),
('stats','Цифри',mk_sites.stats([('14','освітніх програм'),('1 280','студентів'),('5','кафедр'),('1917','рік заснування ХДУ')])),
('tiles','Швидкі посилання',mk_sites.sec('Швидкі посилання',mk_sites.tiles([('school','Освітні програми'),('calendar','Розклад'),('books','Бібліотека'),('news','Новини')]))),
('tabs','Програми у вкладках',mk_sites.sec('Освітні програми',mk_sites.progtabs('pb',mk_sites.DEP_P))),
('news','Новини',mk_sites.sec('Новини',mk_sites.news('Заголовок новини: 40–90 знаків','Анонс у 2–4 речення.','14 березня 2027','2027-03-14')+mk_sites.news('Друга новина','Анонс другої новини.','10 березня 2027','2027-03-10','photo-2.svg'),('#','Архів новин'))),
('countdown','Відлік до терміну',c17.countdown('pb')),
('stepper','Етапи процесу',mk_sites.sec('Як вступити',c17.stepper('pb',1))),
('chips','Картки з фільтром',mk_sites.sec('Проєкти',c17.chips('pb'))),
('program','Програма події',mk_sites.sec('Програма',c17.program('pb'))),
('speakers','Люди / спікери',mk_sites.sec('Команда',c17.speakers('pb'))),
('persons','Склад (person-card)',mk_sites.sec('Керівництво','<ul class="person-list">'+mk_sites.person('Ім\'я Прізвище','Посада','Одне речення про людину.','name@ksu.ks.ua')+'</ul>')),
('schedule','Розклад',mk_sites.sec('Консультації',c17.sched('pb'))),
('testimonials','Відгуки',mk_sites.sec('Відгуки',c17.testi('pb'))),
('history','Історія',mk_sites.sec('Історія',c17.history('pb',True))),
('docs','Документи',mk_sites.sec('Документи','<ul class="doc-list"><li><a href="#">Положення про підрозділ</a><span class="doc-meta">PDF · 420 КБ</span></li><li><a href="#">План роботи</a><span class="doc-meta">PDF · 1,1 МБ</span></li></ul>')),
('faq','Питання і відповіді',mk_sites.sec('Часті питання',mk_sites.faq([('Питання 1?','Відповідь 1.'),('Питання 2?','Відповідь 2.')]))),
('campus','Як дістатися',mk_sites.sec('Як дістатися',c17.campus('pb'))),
('form','Форма реєстрації',mk_sites.sec('Реєстрація',c17.regform('pb'))),
('cta','Фінальний заклик','<div class="mk-cta"><h2>Готові долучитися?</h2><a class="btn-cta" href="#">Головна дія</a></div>'),
]
DEFAULT=['hero','stats','tabs','news','persons','cta']

page('tools','Інструменти','Генератор обкладинок, перевірка контрасту, конструктор сторінки, підпис листа і лок-ап',
B_NEW+lead('Інструменти роблять за вас рутинну частину: обкладинку в кольорах ХДУ, перевірку, чи читається текст на фоні, каркас сторінки з готових блоків. Усе працює в браузері, нічого нікуди не надсилається.')+
'<div class="gcards">'+''.join(f'<div class="gcard"><h3><a href="@@{s}">{t}</a></h3><p>{d}</p></div>' for s,t,d in [('tool-cover','Генератор обкладинок','PNG для соцмереж, новини чи афіші в стилі ХДУ'),('tool-contrast','Перевірка контрасту','Чи читається текст на фоні: AA / AAA'),('tool-page-builder','Конструктор сторінки','Зберіть каркас сторінки з блоків і скопіюйте код'),('bo-signature','Генератор підпису листа','HTML-підпис для службової пошти'),('logo-units','Конструктор лок-апу','Підпис підрозділу поруч з емблемою')])+'</div>'+
note('Інструменти працюють на сайті гайда (GitHub Pages). Якщо відкрити сторінку з диска (file://), браузер не дасть зберегти PNG з емблемою; тоді відкрийте гайд в інтернеті.'))

page('tool-cover','Генератор обкладинок','Обкладинка в стилі ХДУ для допису, сторіз, новини чи афіші: заповніть поля і завантажте PNG',
B_NEW+lead('Оберіть формат, впишіть мітку, заголовок і підзаголовок. Генератор сам розставить емблему, поля і розміри тексту за правилами <a href="@@bo-social">дописів у соцмережах</a>.')+
facts([('Формати','1080×1350, 1080×1080, 1080×1920, 1200×630, 1280×720','new'),('Фони','Синій градієнт брендбука, темно-синій, білий','new'),('Результат','PNG у повному розмірі','new')])+
'<div class="demo"><div class="demo__bar"><b>Генератор</b></div><div class="demo__view"><div class="lkb" data-tool="cover"><div class="lkb__f">'
'<label>Формат<select data-f="fmt"><option value="1080x1350">Instagram 4:5 · 1080×1350</option><option value="1080x1080">Квадрат · 1080×1080</option><option value="1080x1920">Сторіз · 1080×1920</option><option value="1200x630">Посилання, банер · 1200×630</option><option value="1280x720">YouTube, Telegram · 1280×720</option></select></label>'
'<label>Фон<select data-f="bg"><option value="grad">Синій градієнт</option><option value="navy">Темно-синій</option><option value="white">Білий</option></select></label>'
'<label>Мітка (до 30 знаків)<input data-f="kicker" maxlength="30" value="Новини ХДУ"></label>'
'<label>Заголовок (до 60 знаків)<input data-f="title" maxlength="60" value="Друге місце на хакатоні EdTech 2027"></label>'
'<label>Підзаголовок (до 60 знаків)<input data-f="sub" maxlength="60" value="Факультет цифрових технологій"></label>'
'<label>Дата чи плашка (необовʼязково)<input data-f="badge" maxlength="24" value=""></label>'
'</div><div class="lkb__p"><canvas data-out width="1080" height="1350" style="width:100%;max-width:340px;height:auto;border-radius:8px;box-shadow:var(--elevation-1)" role="img" aria-label="Прев\'ю обкладинки"></canvas><p style="margin:.75rem 0 0"><button type="button" class="btn-cta" data-act="png">Завантажити PNG</button></p><ul class="lkb__o" data-warn></ul></div></div></div></div>'+
f'<img src="@@img/logo-main-color.webp" alt="" data-emblem hidden>'+JS+
h2('Правила, які перевіряє генератор '+B_NEW)+rules('Заголовок до 7 слів: довший генератор підсвітить.','Емблема на білій підкладці з полем ¼ діаметра.','Безпечна зона сторіз: текст не ближче 250 px до верху і 340 px до низу.','Кольори тільки з брендбука і токенів.')+
see(('bo-social','Дописи в соцмережах'),('bo-stories','Сторіз'),('bo-posters','Афіші')))

opts=''.join(f'<option value="{h}">{t} · {h}</option>' for n,t,h,_ in PAL)
page('tool-contrast','Перевірка контрасту','Чи читається текст на фоні: розрахунок за WCAG 2.2 і готова таблиця пар кольорів ХДУ',
B_NEW+lead('Контраст між текстом і фоном має бути не менше 4,5:1 для звичайного тексту і 3:1 для великого (від 24 px або 19 px жирним). Оберіть кольори з палітри ХДУ або впишіть свої.')+
facts([('AA','4,5:1 звичайний текст, 3:1 великий','sg'),('AAA','7:1 звичайний, 4,5:1 великий','sg'),('Формула','Відносна яскравість sRGB, WCAG 2.2 § 1.4.3','sg')])+
f'<div class="demo"><div class="demo__bar"><b>Перевірка</b></div><div class="demo__view"><div class="lkb" data-tool="contrast"><div class="lkb__f"><label>Текст<select data-f="fg">{opts.replace(chr(34)+"#1E293B"+chr(34),chr(34)+"#1E293B"+chr(34)+" selected")}</select></label><label>або HEX<input data-f="fgx" placeholder="#1E293B" pattern="#?[0-9A-Fa-f]{{6}}"></label><label>Фон<select data-f="bg">{opts.replace(chr(34)+"#FFFFFF"+chr(34),chr(34)+"#FFFFFF"+chr(34)+" selected")}</select></label><label>або HEX<input data-f="bgx" placeholder="#FFFFFF"></label></div>'
'<div class="lkb__p"><div data-out style="padding:18px;border-radius:10px;border:1px solid var(--outline-variant)"><p style="margin:0;font-size:1rem">Звичайний текст 16 px: Херсонський державний університет</p><p style="margin:.5rem 0 0;font-size:1.5rem;font-weight:700">Великий текст 24 px</p></div><p data-ratio style="font-size:1.6rem;font-weight:800;margin:.75rem 0 .25rem"></p><ul class="lkb__o" data-res aria-live="polite"></ul></div></div></div></div>'+JS+
h2('Перевірені пари кольорів ХДУ '+B_NEW)+'<p>Пари з палітри, що проходять хоча б «AA великий». Пари, що не проходять, у таблицю не потрапили: їх не використовуйте для тексту.</p>'+pairs_table()+
h2('Чого уникати '+B_NEW)+table(['Пара','Контраст','Чому'],[[f'#FFFFFF на #F59E0B',f'{ratio("#FFFFFF","#F59E0B"):.2f}:1','Білий текст на помаранчевій кнопці не читається; на <code>.btn-cta</code> текст темний'],[f'#66B6E7 на #FFFFFF',f'{ratio("#66B6E7","#FFFFFF"):.2f}:1','Небесний тільки для фону і графіки'],[f'#8E8F91 на #FFFFFF',f'{ratio("#8E8F91","#FFFFFF"):.2f}:1','Сірий брендбука для тексту лише великим'],[f'#0266B1 на #16315C',f'{ratio("#0266B1","#16315C"):.2f}:1','Синій на темно-синьому зливається']])+
see(('color-use','Кольорові пари'),('colors','Кольори'),('a11y-check','Перевірка доступності')))

data=json.dumps({k:(t,S(h)) for k,t,h in BLOCKS},ensure_ascii=False).replace('</','<\\/')
chk=''.join(f'<li><label><input type="checkbox" value="{k}"{" checked" if k in DEFAULT else ""}> {t}</label></li>' for k,t,_ in BLOCKS)
page('tool-page-builder','Конструктор сторінки','Зберіть каркас сторінки підрозділу з готових блоків гайда і скопіюйте код',
B_NEW+lead('Позначте потрібні блоки, розставте їх стрілками і подивіться результат. Код можна вставити в <a href="@@dev-kit">стартовий шаблон</a> між тегами <code>&lt;main&gt;</code>. Блоки ті самі, з яких зібрано <a href="@@mk-overview">макети</a>.')+
facts([('Блоків','19: офіційні класи kspu.edu і компоненти розширення','new'),('Результат','HTML-каркас з умовними текстами','new'),('Потрібно','CSS стартового шаблону + ksu-ext.css + mk.css','new')])+
'<link rel="stylesheet" href="@@examples/_assets/css/mk.css">'+
'<div class="demo"><div class="demo__bar"><b>Конструктор</b></div><div class="demo__view"><div class="pb" data-tool="builder" style="display:grid;grid-template-columns:minmax(14rem,18rem) 1fr;gap:20px;align-items:start">'
f'<div><p style="margin:0 0 .5rem;font-weight:700">Блоки</p><ul data-list style="list-style:none;margin:0;padding:0;display:grid;gap:4px">{chk}</ul><p style="margin:1rem 0 .5rem;font-weight:700">Порядок</p><ol data-order style="margin:0;padding-left:1.2rem;display:grid;gap:4px;font-size:.9rem"></ol><p style="display:flex;gap:8px;flex-wrap:wrap;margin:1rem 0 0"><button type="button" class="btn-cta" data-act="copy">Скопіювати HTML</button></p><p data-msg aria-live="polite" style="font-size:.85rem;color:var(--on-surface-variant)"></p></div>'
'<div data-out class="mk-col" style="border:1px solid var(--outline-variant);border-radius:12px;padding:16px;background:var(--surface);max-height:900px;overflow:auto"></div></div></div></div>'
f'<script type="application/json" id="pb-blocks">{data}</script>'+JS+
h2('Порядок блоків '+B_NEW)+rules('Першим банер: хто ви і головна дія.','Цифри і швидкі посилання одразу під банером.','Головний вміст (програми, проєкти, програма події) вище новин.','Контакти, «Як дістатися» і заклик наприкінці.','Не більше 8 блоків на головній: решту на внутрішні сторінки.')+
see(('mk-overview','Макети'),('dev-pages','Сторінки свого сайту'),('fd-grid','Сітка')))
