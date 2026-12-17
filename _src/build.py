import re, os, html, json, shutil, sys
SRC=os.path.join(os.path.dirname(os.path.abspath(__file__)),'pages.html')
OUT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
raw=open(SRC,encoding='utf-8').read()
A={}
raw=raw.split('<div class="related" id="related">')[0]
for chunk in raw.split('<article class="page" ')[1:]:
    m=re.match(r'id="p-(.*?)" data-t="(.*?)" data-g="(.*?)" data-d="(.*?)">',chunk)
    body=chunk[m.end():];body=body[:body.rfind('</article>')]
    A[m[1]]=dict(t=m[2],d=m[4],body=body.strip())

def split_h2(body):
    """preamble + [(title, html)] по <h2>"""
    parts=re.split(r'(?=<h2[ >])',body)
    pre=parts[0];secs=[]
    for p in parts[1:]:
        h=re.match(r'<h2[^>]*>(.*?)</h2>',p,re.S)
        title=re.sub(r'<[^>]+>','',h[1]).strip()
        secs.append((title,p[h.end():]))
    return pre,secs
def sec(body,startswith):
    pre,s=split_h2(body)
    for t,h in s:
        if t.startswith(startswith):return h
    raise KeyError(startswith)
def without(body,*titles):
    pre,s=split_h2(body)
    return pre+''.join(f'<h2>{t}</h2>{h}' if '<span' not in t else '' for t,h in s if not any(t.startswith(x) for x in titles)) if False else _rebuild(body,titles)
def _rebuild(body,titles):
    parts=re.split(r'(?=<h2[ >])',body);out=parts[0]
    for p in parts[1:]:
        h=re.match(r'<h2[^>]*>(.*?)</h2>',p,re.S);t=re.sub(r'<[^>]+>','',h[1]).strip()
        if not any(t.startswith(x) for x in titles):out+=p
    return out
B_BB='<span class="src src--bb">Брендбук</span>';B_SG='<span class="src src--sg">Стайлгайд</span>';B_NEW='<span class="src src--new">Розширення</span>'
P={}  # slug -> dict(t,d,body)
def add(slug,t,d,body):P[slug]=dict(t=t,d=d,body=body)
for k,v in A.items():add(k,v['t'],v['d'],v['body'])

# ---------- Логотип: розміщення, 8 підсторінок ----------
CASES=[('header','Шапка сайту','Емблема в шапці kspu.edu і сайтів підрозділів',0),
('footer','Футер','Логотип у бренд-колонці футера на темному фоні',1),
('banner','Банер і обкладинка новини','Куди ставити логотип на банері з фото',2),
('avatar','Аватар у соцмережах','Кругле поле Facebook, Instagram, Telegram, YouTube',3),
('favicon','Фавікон і іконка застосунку','Малий логотип у 16–512 px',4),
('document','Документ А4 і бланк','Відступи в мм з брендбука',5),
('slides','Слайд презентації','Титульний і фінальний слайди',6),
('partners','Ряд з логотипами партнерів','Спільні матеріали, гранти, конференції',7)]
EXTRA={
'header':'<h2>Покроково</h2><ol class="steps"><li>Шапку задає тема сайту. Редактор її не змінює.</li><li>Для сайту підрозділу на іншому домені візьміть файл «MAIN LOGO color» з папки брендбука.</li><li>Експортуйте PNG 120×120 px (2× для 60 px) або SVG.</li><li>Поставте емблему ліворуч, назву праворуч з відступом 12 px.</li><li>Обгорніть емблему і назву одним посиланням на головну, alt: «Херсонський державний університет, головна».</li></ol>',
'footer':'<h2>Покроково</h2><ol class="steps"><li>Використайте той самий файл, що й у шапці.</li><li>Якщо фон футера темний, поставте емблему на білу круглу підкладку або візьміть білу лінійну версію з брендбука.</li><li>Розмір 40–60 px, назва у 2 рядки праворуч.</li></ol>',
'banner':'<h2>Покроково</h2><ol class="steps"><li>Оберіть фото, де лівий верхній або лівий нижній кут спокійний.</li><li>Додайте затемнення 40–55%.</li><li>Поставте білу лінійну емблему шириною до 12% банера, з полем ¼ діаметра від краю.</li><li>Заголовок і кнопку пишіть у розмітці банера (див. «Банери»), не в картинці.</li></ol>',
'avatar':'<h2>Покроково</h2><ol class="steps"><li>Полотно 400×400 px, білий фон.</li><li>Кольорова емблема по центру, діаметр 88–92% полотна.</li><li>Перевірте, що кільце з назвою не обрізається круглою маскою соцмережі.</li><li>Факультетський акаунт ставить логотип факультету тим самим способом.</li></ol>',
'favicon':'<h2>Покроково</h2><ol class="steps"><li>Візьміть «MAIN LOGO HDU SMALL transparent» з папки брендбука.</li><li>Експортуйте 16, 32 px (favicon.ico), 180 px (apple-touch-icon) і 512 px (manifest).</li><li>Для 180 і 512 px додайте білий фон і поле 10% з кожного боку.</li></ol><div class="codewrap"><pre><code>&lt;link rel="icon" href="/favicon.ico" sizes="32x32"&gt;\n&lt;link rel="apple-touch-icon" href="/apple-touch-icon.png"&gt;</code></pre></div>',
'document':'<h2>Покроково</h2><ol class="steps"><li>Поля документа від 20 мм, логотип у лівому верхньому куті поля.</li><li>Назва університету праворуч від логотипа з відступом 3–8 мм.</li><li>Від логотипа до заголовка документа щонайменше 15 мм.</li><li>Шрифт тексту: Montserrat або Segoe UI. Romul тільки для дипломів і свідоцтв.</li></ol>',
'slides':'<h2>Покроково</h2><ol class="steps"><li>Завантажте «ХДУ шаблон презентації.pptx» з розділу «Фірмовий стиль університету».</li><li>Не переміщуйте логотип у шаблоні: його місце вже визначене.</li><li>На внутрішніх слайдах логотип не дублюйте.</li></ol>',
'partners':'<p>Детальні правила порядку і відстаней на сторінці <a href="@@logo-cobrand">Спільні логотипи з партнерами</a>.</p>'}
for slug,t,d,i in CASES:
    add('pl-'+slug,t,d,f'{B_BB} {B_NEW}<p class="lead">{d}.</p><div class="demo"><div class="demo__bar"><b>Макет</b><span class="sp"></span><span data-pl-size="{i}"></span></div><div class="demo__view" data-pl="{i}" style="min-height:200px;display:grid;align-content:center"></div></div><div class="dd"><div class="do"><h4>Правила</h4><ul data-pl-do="{i}"></ul></div><div class="dont"><h4>Не можна</h4><ul data-pl-dont="{i}"></ul></div></div>'+EXTRA.get(slug,''))
P['logo-placement']['d']='Огляд усіх випадків і інтерактивний перемикач'

# ---------- Лок-апи: 12 варіантів ----------
L='@@img/logo-main-color.webp'
def lk(code,name,lines,where,desc,art,cls='',style=''):
    return f'<div class="lk" id="lk-{code.lower()}"><div class="art {cls}" style="{style}">{art}</div><h4>{code}. {name}</h4><p class="spec">{lines}</p><p><b>Де:</b> {where}</p><p>{desc}</p></div>'
UNI='Херсонський державний університет';EN='Kherson State University'
def ln(n,t,extra=''):return f'<div class="l{n}"{extra}>{t}</div>'
E_=f'<img src="{L}" alt="">';BAR='<div class="bar"></div>'
lockups=[
lk('0','Тільки емблема','Без рядків','аватари соцмереж, фавікон, водяний знак, місця вужчі за 200 px','Назву не пишемо. Емблема сама містить назву в кільці.',f'<img src="{L}" alt="" style="width:72px">','','justify-content:center'),
lk('A','Головний','Рядки 1, 2','шапка kspu.edu, титульний слайд, бланк','Так зроблено шапку kspu.edu: емблема 60×60, рядок 1 жирним, рядок 2 великими дрібно.',f'{E_}<div>{ln(1,UNI)}{ln(2,"Kherson State University · Sapere aude! · засновано 1917")}</div>'),
lk('B','Для футера','Рядок 1 у два рядки','футер kspu.edu і сайтів підрозділів, вузькі колонки','Так зроблено футер kspu.edu: перенос після «Херсонський».',f'{E_}<div>{ln(1,"Херсонський<br>державний університет")}</div>'),
lk('C','Університет + підрозділ','Рядки 5, 3','шапки сторінок факультетів і служб, банери розділу','Університет зверху дрібно великими, підрозділ нижче звичайним регістром.',f'{E_}{BAR}<div>{ln(5,UNI)}{ln(3,"Факультет цифрових технологій, природничих наук та математики")}</div>'),
lk('D','Підрозділ першим','Рядки 3, 5','служби з короткою назвою до 30 знаків','Для коротких назв, які мають бути помітні першими.',f'{E_}{BAR}<div>{ln(3,"Приймальна комісія")}{ln(5,UNI)}</div>'),
lk('E','Університет + підрозділ + рівень','Рядки 5, 3, 4','кафедри, лабораторії, центри всередині факультету','Три рівні. Рядок 4 звичайним регістром, дрібніше за рядок 3.',f'{E_}{BAR}<div>{ln(5,UNI)}{ln(3,"Факультет філології, журналістики та мистецтв")}{ln(4,"Кафедра журналістики")}</div>'),
lk('F','Підрозділ + рівень','Рядки 3, 4','сторінки всередині сайту, де шапка вже має лок-ап A; афіші подій','Університет уже названо поруч, тому рядок 5 опускаємо.',f'{E_}{BAR}<div>{ln(3,"Дні науки ХДУ 2026")}{ln(4,"15–17 травня · онлайн і офлайн")}</div>'),
lk('G','Вертикальний','Емблема над рядками 3, 5','квадратні формати: бейдж, обкладинка, вузький футер','Текст по центру, до 3 рядків на назву.',f'{E_}{ln(3,"Наукова бібліотека")}{ln(5,UNI)}','stack'),
lk('H','Вертикальний + рівень','Емблема над рядками 5, 3, 4','квадратні формати для кафедр','Найдовший варіант. Перевірте, що вміщується без переносу посеред слова.',f'{E_}{ln(5,"Факультет медицини, здоров\'я та спорту")}{ln(3,"Кафедра фізичної терапії")}','stack'),
lk('I','Англійський','Рядки 5, 3 англійською','англійська версія сайту, міжнародні матеріали','Тільки Kherson State University, не KSPU і не транслітерація.',f'{E_}{BAR}<div>{ln(5,EN)}{ln(3,"International Office")}</div>'),
lk('J','Двомовний','Рядок 1 українською + рядок 1 англійською','спільні проєкти з іноземними партнерами, бейджі конференцій','Англійський рядок тією самою гарнітурою, накреслення 500.',f'{E_}<div>{ln(1,UNI," style=\'font-size:14px\'")}{ln(1,EN," style=\'font-size:14px;font-weight:500\'")}</div>'),
lk('K','З логотипом підрозділу','Емблема + логотип підрозділу + рядок 3','підрозділ має власний логотип з брендбука','ХДУ завжди першим, між знаками розділювач.',f'{E_}{BAR}<img src="@@img/logo-small-color.webp" alt="" style="width:52px">{ln(3,"Студентський парламент")}'),
lk('L','Інверсний','Рядки 5, 3 на темному фоні','темні банери, футер, обкладинки','Емблема на білій круглій підкладці, текст білий.',f'<span class="underlay" style="width:66px;padding:4px"><img src="{L}" alt="" style="width:100%"></span><div class="bar" style="background:rgba(255,255,255,.4)"></div><div>{ln(5,UNI," style=\'color:#C7E0F4\'")}{ln(3,"Волонтерський центр"," style=\'color:#fff\'")}</div>','','background:var(--brand-navy)'),
]
ub=A['logo-units']['body']
pre,secs=split_h2(ub)
LINES=f'''<h2>Рядки лок-апу {B_SG} {B_NEW}</h2><p>Кожен варіант лок-апу складається з пронумерованих рядків. Рядки 1 і 2 взято з шапки kspu.edu, рядки 3–5 доповнюють систему для підрозділів.</p>
<div class="demo"><div class="demo__bar"><b>Схема рядків</b></div><div class="demo__view"><div class="lk-anatomy">{E_}<div class="bar"></div><div><div class="la"><span class="n">5</span><div class="l5">{UNI}</div></div><div class="la"><span class="n">1</span><div class="l1">{UNI}</div></div><div class="la"><span class="n">2</span><div class="l2">Kherson State University · Sapere aude! · засновано 1917</div></div><div class="la"><span class="n">3</span><div class="l3">Факультет цифрових технологій</div></div><div class="la"><span class="n">4</span><div class="l4">Кафедра інформатики</div></div></div></div></div></div>
<table class="stack"><thead><tr><th>Рядок</th><th>Що пишемо</th><th>Накреслення</th><th>Регістр</th><th>Макс.</th></tr></thead><tbody>
<tr><td><b>1</b></td><td>Херсонський державний університет</td><td>Montserrat 700, 20,8 px у шапці (1.3rem), колір <code>--primary</code></td><td>звичайний, з великої</td><td>1 рядок; у футері 2</td></tr>
<tr><td><b>2</b></td><td>Kherson State University · Sapere aude! · засновано 1917</td><td>Montserrat 500, 11,5 px (0.72rem), трекінг 0.04em, <code>--on-surface-variant</code></td><td>ВЕРХНІЙ (через CSS)</td><td>1 рядок</td></tr>
<tr><td><b>3</b></td><td>Назва підрозділу: факультет, служба, подія</td><td>Montserrat 600, 16–18 px, <code>--primary</code></td><td>звичайний, з великої</td><td>60 знаків, до 2 рядків</td></tr>
<tr><td><b>4</b></td><td>Рівень нижче: кафедра, лабораторія, дата події</td><td>Montserrat 500, 13–14 px, <code>--on-surface-variant</code></td><td>звичайний</td><td>45 знаків, 1 рядок</td></tr>
<tr><td><b>5</b></td><td>Вищий рівень над підрозділом: університет або факультет</td><td>Montserrat 600, 11,5 px, трекінг 0.04em, <code>--on-surface-variant</code></td><td>ВЕРХНІЙ (через CSS)</td><td>1 рядок</td></tr>
<tr><td>Розділювач</td><td>Вертикальна лінія між емблемою і текстом</td><td>1–2 px, <code>--outline-variant</code>, висота тексту</td><td>—</td><td>—</td></tr></tbody></table>
<div class="dd"><div class="do"><h4>Так</h4><ul><li>Набирайте текст звичайним регістром. Великі літери в рядках 2 і 5 робить стиль.</li><li>Відступ від емблеми до тексту 12 px (на друку 3–8 мм).</li><li>Висота тексту не більша за висоту емблеми.</li></ul></div><div class="dont"><h4>Не так</h4><ul><li>Рядок 3 ВЕЛИКИМИ ЛІТЕРАМИ.</li><li>Рядок 1 і рядок 5 в одному лок-апі.</li><li>Більше трьох рядків тексту.</li><li>Абревіатура ХДУ замість повної назви.</li></ul></div></div>'''
newlock=LINES+f'<h2>13 варіантів лок-апу {B_NEW}</h2><p>Варіант обирається за довжиною назви, форматом і мовою. Під кожним вказано рядки: «Рядки 5, 3» означає дрібний рядок університету над назвою підрозділу.</p><div class="lockups">'+''.join(lockups)+'</div>'
newlock+=f'''<h2>Конструктор лок-апу {B_NEW}</h2><p>Оберіть варіант і введіть назву: прев'ю покаже, як виглядатиме підпис, і підкаже, якщо правило порушено.</p>
<div class="demo"><div class="demo__bar"><b>Конструктор</b><span class="sp"></span><label class="ctrl">Варіант <select id="lkbOpt"><option value="C">C · Рядки 5, 3</option><option value="D">D · Рядки 3, 5</option><option value="E" selected>E · Рядки 5, 3, 4</option><option value="F">F · Рядки 3, 4</option><option value="G">G · вертикальний 3, 5</option><option value="H">H · вертикальний 5, 3, 4</option><option value="I">I · англійський</option><option value="L">L · інверсний</option></select></label></div>
<div class="lkb"><div class="lkb__f"><label>Рядок 3, підрозділ<input id="lkb3" value="Факультет цифрових технологій, природничих наук та математики"></label><label>Рядок 4, рівень<input id="lkb4" value="Кафедра комп'ютерних наук"></label><label>Рядок 5, вищий рівень<input id="lkb5" value="{UNI}"></label></div><div class="lkb__p"><div class="lk"><div class="art" id="lkbArt"></div></div><ul id="lkbOut" class="lkb__o"></ul></div></div></div>
<h2>Шапка і футер налаштовуються окремо</h2><table class="stack"><thead><tr><th>Місце</th><th>Варіант</th><th>Хто змінює</th></tr></thead><tbody><tr><td>Шапка kspu.edu</td><td>A: емблема 60×60, рядки 1, 2</td><td>Вебмайстер. Редактор не змінює</td></tr><tr><td>Футер kspu.edu</td><td>B: емблема 60×60, рядок 1 у два рядки</td><td>Вебмайстер</td></tr><tr><td>Банер розділу, обкладинки</td><td>C, D, E або L</td><td>Редактор розділу за цим гайдом</td></tr><tr><td>Окремий сайт підрозділу</td><td>C або E у шапці, B у футері</td><td>Розробник сайту, погодження з вебмайстром</td></tr><tr><td>Друк, презентації</td><td>A, C, E, G за форматом</td><td>Автор матеріалу</td></tr></tbody></table>
<h2>Власний логотип підрозділу</h2><ol class="steps"><li>Перевірте, чи є логотип підрозділу в папці «Логотипи підрозділів» брендбука. Новий логотип без погодження не створюйте.</li><li>Підготуйте файл: SVG або прозорий PNG, від 120×120 px (удвічі більше за показ 60 px), до 1 МБ.</li><li>Використовуйте варіант K: емблема ХДУ першою, розділювач, логотип підрозділу, рядок 3.</li><li>Alt для посилання з лок-апом: «Назва підрозділу, Херсонський державний університет, головна».</li></ol>
<div class="note note--warn"><p>Власний логотип підрозділу ставимо <b>поряд</b> з емблемою ХДУ (варіант K) або в тілі сторінки. У шапці kspu.edu замість емблеми ХДУ його не ставимо.</p></div>
<h2>Часті питання</h2><div class="ksu-faq"><details><summary>Які розміри файлу емблеми для сайту?</summary><p>Показ 60×60 px, файл 120×120 px або SVG. Для фавікона і аватара див. сторінки розміщення.</p></details><details><summary>Назва підрозділу задовга і не вміщується.</summary><p>Перенесіть рядок 3 на два рядки за змістом або візьміть вертикальний варіант G чи H. Скорочувати офіційну назву не можна.</p></details><details><summary>Чому рядки 2 і 5 великими, а 3 ні?</summary><p>Великі літери позначають службовий рівень (університет), звичайні позначають головну назву (підрозділ). Так одразу видно, що головне.</p></details><details><summary>Чи можна змінити колір тексту лок-апу?</summary><p>Ні. На світлому фоні <code>--primary</code> і <code>--on-surface-variant</code>, на темному білий і #C7E0F4.</p></details></div>'''
P['logo-units']['body']=pre+''.join(f'<h2>{t}</h2>{h}' for t,h in secs if not t.startswith('Варіанти'))+newlock
P['logo-units']['t']='Лок-апи, факультети і підрозділи'

# ---------- Меню ----------
mb=A['menu']['body']
add('menu-add','Як додати сторінку в меню','Покроково: дерево сторінок, коротка назва, порядок',B_SG+' '+B_NEW+'<p class="lead">Меню будується з дерева сторінок. Щоб пункт з\'явився в меню, сторінку створюють у правильній гілці і вмикають показ у меню.</p>'+sec(mb,'Як додати')+'<h2>Перевірка після додавання</h2><ul><li>Пункт не довший за 60 знаків і не дублює інший пункт.</li><li>Англійська назва заповнена.</li><li>У розділі не більше 25 пунктів.</li><li>Хлібні крихти на новій сторінці показують правильний шлях.</li></ul>')
P['menu']['body']=_rebuild(mb,['Як додати'])
# ---------- Посилання ----------
lb=A['links']['body']
add('anchors','Посилання на розділ сторінки','Якорі, id заголовків, зміст сторінки',B_SG+'<p class="lead">Щоб послатися на конкретний розділ довгої сторінки, дайте заголовку ідентифікатор і посилайтеся на нього через #.</p>'+sec(lb,'Посилання на розділ')+'<h2>Правила для id</h2><ol class="rules"><li>Латиницею, малими літерами, слова через дефіс: <code>admission-documents</code>.</li><li>Унікальний у межах сторінки.</li><li>Не змінюйте id після публікації: на нього вже можуть посилатися.</li></ol><p>Чотири і більше таких посилань у бічній колонці сайт сам перетворить на зміст (див. <a href="@@sidebar">Бічна колонка</a>).</p>')
add('internal-links','Внутрішні посилання і токени','Посилання на сторінки kspu.edu, що не ламаються',B_SG+'<p class="lead">Посилання на сторінки і файли сайту зберігаються токенами. Тому вони не ламаються після перейменування чи переносу сторінки.</p>'+sec(lb,'Внутрішні')+'<h2>Як вставити</h2><ol class="steps"><li>Виділіть текст у редакторі.</li><li>Натисніть кнопку посилання на панелі.</li><li>Почніть вводити назву сторінки і оберіть її зі списку.</li><li>Збережіть. Сайт запише <code>[%PageID:номер%]</code>.</li><li>Для файлу використайте кнопку «📎 Файл» або ID з кнопки 🆔 у файл-менеджері.</li></ol><div class="codewrap"><pre><code>[%PageID:775%]      → адреса сторінки\n[%FileID:{guid}%]   → адреса файлу</code></pre></div>')
P['links']['body']=_rebuild(lb,['Внутрішні','Посилання на розділ'])
# ---------- Футер ----------
pf=A['prefooter']['body']
add('services-strip','Стрічка сервісів','Логотипи сервісів над футером',B_SG+'<p class="lead">Нескінченна стрічка логотипів сервісів, якими користуються студенти й викладачі. Стоїть над футером на кожній сторінці.</p>'+sec(pf,'Стрічка')+'<h2>Як наповнити</h2><ol class="steps"><li>Адмінка → «🎞 Стрічка сервісів» (/admin/services, лише адміністратори).</li><li>Для кожного сервісу: логотип зі сховища, назва українською й англійською, адреса.</li><li>Порядок кнопками ▲▼, зайве видаляють ✕.</li><li>Рядок без назви або адреси не зберігається.</li></ol>')
add('global-message','Глобальне оголошення','Термінова смуга над шапкою',B_NEW+'<p class="lead">Одна смуга над шапкою для термінових повідомлень на всьому сайті.</p>'+sec(pf,'Глобальне'))
add('footer-edit','Як змінити футер','Що надіслати вебмайстру і як перевірити',B_NEW+'<p class="lead">Футер змінює тільки адміністратор сайту. Редактор готує запит, адміністратор вносить зміни, редактор перевіряє.</p><h2>Що надіслати</h2><ol class="steps"><li>Колонку футера: Університет, Абітурієнту, Студенту чи Офіційні ресурси.</li><li>Текст посилання українською та англійською, до 45 знаків.</li><li>Адресу: сторінку kspu.edu або зовнішній сайт.</li><li>Причину: чому це потрібно на кожній сторінці сайту.</li></ol><p>Адреса для запиту: webmaster@ksu.ks.ua.</p><h2>Що перевірити після зміни</h2><ul><li>У колонці не більше 8 посилань.</li><li>Зовнішнє посилання відкривається в новій вкладці.</li><li>Англійська версія футера теж оновилась.</li><li>На телефоні колонки стали у 2 ряди і нічого не обрізалось.</li></ul><h2>Що не йде у футер</h2><ul><li>Новини, події, банери.</li><li>Посилання на окремі кафедри чи особисті сторінки.</li><li>Логотипи партнерів (для них є слайдер у контенті).</li></ul>')
# ---------- Картки ----------
cb=A['cards']['body']
add('card-news','Новина у стрічці','Картка новини, фото, анонс',B_SG+sec(cb,'Новина у стрічці')+'<div class="note"><p>Розмітку картки новини будує модуль Publisher/Aggregator. Вручну її не пишуть: редактор заповнює поля новини, сайт сам робить картку, сторінку і прев\'ю для соцмереж.</p></div><h2>Покроково</h2><ol class="steps"><li>Адмінка → модуль новин → форма новини.</li><li>Заповніть заголовок і анонс обома мовами.</li><li>Додайте фото в поле «Фото новини»: 16:9, від 1200×675 px.</li><li>Заповніть SEO-опис. Прев\'ю у Facebook і Telegram сформується автоматично.</li></ol><ul><li>Заголовок до 90 знаків, без крапки.</li><li>Анонс до трьох рядків, без «Шановні колеги!».</li></ul>')
add('card-person','Картка особи','person-card для керівництва і викладачів',B_SG+sec(cb,'Картка особи')+'<ul><li>Фото вертикальне 3:4, від 600×800 px, alt «Фото: ПІБ».</li><li>Посада, ступінь, звання одним рядком.</li><li>Біографія 1–3 речення.</li><li>Пошта і телефон є посиланнями.</li></ul>')
add('card-event','Картка події','ksu-event для анонсів',B_NEW+sec(cb,'Картка події')+'<ul><li>Дата в плашці: день і місяць скорочено.</li><li>Другий рядок: повна дата, час, місце або «онлайн».</li><li>Минулі події прибирайте з анонсів наступного дня.</li></ul>')
P['cards']['body']=B_SG+' '+B_NEW+'<p class="lead">Картка показує один об\'єкт: новину, особу, подію або цифру. Обирайте тип за тим, що показуєте.</p><table class="stack"><thead><tr><th>Тип</th><th>Коли</th></tr></thead><tbody><tr><td><a href="@@card-news">Новина</a></td><td>Стрічка новин, добірка на головній</td></tr><tr><td><a href="@@card-person">Особа</a></td><td>Керівництво, склад кафедри, контакти</td></tr><tr><td><a href="@@card-event">Подія</a></td><td>Анонси, календар</td></tr><tr><td><a href="@@stats">Статистика</a></td><td>Цифри університету</td></tr></tbody></table><h2>Спільні правила</h2><ol class="rules"><li>Картки в одному ряду одного типу і однакової висоти.</li><li>Уся картка не є посиланням, посиланням є заголовок.</li><li>Тінь тільки elevation-1, радіус 12 px.</li></ol>'
P['cards']['t']='Картки'
P['forms']['body']+='<h2>Код поля</h2>'+'<div class="codewrap"><pre><code>'+html.escape('<div class="field">\n  <label for="email">Електронна пошта <span class="req">*</span></label>\n  <input id="email" type="email" autocomplete="email" required\n         aria-describedby="email-hint email-err" />\n  <p id="email-hint" class="hint">Сюди надішлемо відповідь.</p>\n  <p id="email-err" class="err" hidden>Вкажіть адресу у форматі name@example.com.</p>\n</div>')+'</code></pre></div><p>Для анкет і реєстрацій без розробника див. <a href="@@google-form">Google-форма на сторінці</a>, для зворотного зв\'язку модуль Wish.</p>'
P['cards']['d']='Новина, особа, подія, статистика'

del P['prefooter']
# ---------- нові сторінки v3 ----------
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import c_lib,c1,c2,c3,c4,c5,c6,c7,c8,c9,c10,c11,c12,c13,c14,c15,c16,c17,c18,c19,c20,starter
for k,v in c_lib.NEW.items():
    if k in P: raise SystemExit('dup '+k)
    P[k]=v
for k,v in c4.APPEND.items(): P[k]['body']+=v
for k,v in c5.APPEND.items(): P[k]['body']+=v
for k,v in c8.APPEND.items(): P[k]['body']+=v
for M_ in (c9,c10):
    for k,v in M_.APPEND.items(): P[k]['body']+=v
    for k,v in M_.PREPEND.items():
        b_=P[k]['body'];i_=b_.find('<p class="lead">');j_=b_.find('</p>',i_) if i_>=0 else -1
        if j_>=0:P[k]['body']=b_[:j_+4]+v+b_[j_+4:]
        else:
            m_=re.match(r'(\s*<span class="src[^"]*">[^<]*</span>\s*)+',b_);e_=m_.end() if m_ else 0
            P[k]['body']=b_[:e_]+v+b_[e_:]
for k,a,b in c8.FIX:
    assert a in P[k]['body'],(k,a[:60]);P[k]['body']=P[k]['body'].replace(a,b)
for k,v in c19.APPEND.items():
    b_=P[k]['body'];i_=b_.rfind('<p class="see">Див. також')
    P[k]['body']=(b_[:i_]+v+b_[i_:]) if i_>=0 else b_+v
for k,v in c5.PREPEND.items():
    b=P[k]['body'];i=b.find('<p class="lead">')
    j=b.find('</p>',i) if i>=0 else -1
    P[k]['body']=(b[:j+4]+v+b[j+4:]) if j>=0 else v+b
# ---------- Дерево розділів ----------
TREE=[('start','Початок роботи','Доступ, розділ підрозділу, перші кроки і терміни',['how-to-use','news-or-page',('editing',['edit-mode','page-props','layout-board','block-panel','child-page','page-rights']),'login','site-setup','default-content','prelaunch',('internal',['file-sharing']),'glossary']),
('build','Створення контенту','Сторінки, редактор, посилання, компоненти, медіа, типи сторінок, кращі практики',[
  ('pages',['page-layout','section-options','page-templates']),
  ('modules',[m[0] for m in c7.MODS]),
  ('editor',['toolbar','text-styles','action-links','icons-text','lang-text','word-paste','normalize','editor-images','editor-files','editor-translate','snippets','math']),
  ('links',['internal-links','external','anchors','ext-docs']),
  ('components',['buttons',('cards',['card-news','card-person','card-event','card-examples']),'stats','teaser',('lists',['teaser-vs-list','list-examples']),'spacer','banners','docs',('tables',['table-settings']),'accordion','alerts','gallery','media-row','ksu-tiles','quotes',('forms',['google-form']),'handbook','share']),
  ('media',[('images',['focal','image-meta','photo-sizes','resize-photo']),('alt',['alt-examples']),('video',['video-a11y']),('embeds',['transcripts']),'audio','accessible-pdf',('file-storage',['file-folders','file-find']),'file-names','repository']),
  ('content-types',[('ct-news',['news-form','news-title','news-photo','news-lang','news-dates','news-order','news-aggregator','news-archive','news-feeds','news-subscribe']),('ct-event',['event-series','event-list','event-cats']),('ct-staff',['staff-profiles','staff-related','staff-groups']),('ct-publications',['pub-list']),'ct-policy','ct-registry','ct-leader','ct-grants',('ct-programs',['program-list'])]),
  ('taxonomy',['tax-news','tax-related','tax-best']),
  ('best',['writing','typical-errors',('headings',['heading-examples']),'contacts-info',('ai-ready',['schema-org']),'ai-templates','design-guide'])]),
('manage','Керування сайтом','Шапка, меню, футер, вміст, адреси, пошук, соцмережі',[
  ('sitewide',[('header',['utility']),('menu',['menu-mobile','menu-add','menu-external','menu-dropdown']),'sidebar','breadcrumbs',('footer',['footer-edit','services-strip','global-message'])]),
  ('content-manage',['content-by-type','unpublish','clone-page','history','not-found',('roles',['roles-grant'])]),
  ('urls',['redirects']),('search',['search-results','seo-keywords','sitemaps','robots','llms','lang-versions','analytics','search-console']),('social',['og-share'])]),
('design','Дизайн і бренд','Назва, логотипи і їх розміщення, кольори, шрифти, тема сайту',['name',('logo',['logo-small','logo-versions','logo-clearspace','logo-misuse']),('logo-placement',['pl-'+c[0] for c in CASES]),'logo-units','logo-cobrand',('colors',['color-use']),'type','graphics','theme']),
('support','Підтримка','Доступність, чеклісти, запуск, питання, обмеження, зворотний зв\'язок',['resources',('troubleshooting',['ts-news-missing','ts-no-button','ts-format','ts-stale-form','ts-undo','ts-which-block']),('a11y',['a11y-commitment','a11y-check','a11y-tools','a11y-common','a11y-empty','a11y-target','a11y-panel']),'checklist','content-health',('site-rules',['pol-brand','pol-copyright','pol-privacy','pol-content','pol-social','pol-security','pol-embeds','pol-review','pol-vuln','pol-editorial','pol-terms','pol-cookies','pol-political']),'launch','onboarding','faq','known-issues','roadmap','feedback','ai-use','sg-coverage']),
(c16.GROUP[0],c16.GROUP[1],c16.GROUP[2],c16.ITEMS)]
GF={'whatsnew':'whats-new'}
SL={'page-templates':'templates','site-rules':'policies','pol-brand':'brand','pol-copyright':'copyright','pol-privacy':'privacy','pol-content':'content','pol-social':'social-media','pol-security':'security','pol-embeds':'embeds','pol-review':'review','sg-coverage':'styleguide-coverage','logo-placement':'placement','logo-small':'small','logo-versions':'versions','logo-clearspace':'clear-space','logo-misuse':'misuse','color-use':'contrast','menu-mobile':'mobile','menu-add':'add-page','footer-edit':'edit','internal-links':'internal','card-news':'news','card-person':'person','card-event':'event','logo-units':'lockups','logo-cobrand':'partners','content-types':'page-types','content-manage':'content','ct-news':'news','ct-event':'event','ct-staff':'staff','ct-publications':'publications','ct-policy':'policies','ct-grants':'opportunities','ct-programs':'programs','best':'best-practices','a11y-check':'check','a11y-common':'common-issues','alt-examples':'examples','heading-examples':'examples','table-settings':'customize','video-a11y':'accessibility','image-meta':'metadata','focal':'focal-point','page-props':'properties','layout-board':'layout','page-rights':'permissions','news-form':'form','news-title':'title','news-photo':'photo','news-lang':'english','news-dates':'dates','news-order':'order','news-aggregator':'homepage','news-archive':'archive','news-feeds':'feeds','editor-images':'images','editor-files':'files','editor-translate':'translate','ct-registry':'documents','ct-leader':'leader','typical-errors':'common-mistakes','search-results':'results','seo-keywords':'seo','ts-news-missing':'news-missing','ts-no-button':'no-edit-button','ts-format':'formatting','ts-stale-form':'stale-form','ts-undo':'undo','ts-which-block':'which-module','pol-vuln':'vulnerabilities','news-subscribe':'subscribe','a11y-panel':'panel','pol-editorial':'editorial','pol-terms':'terms','pol-cookies':'cookies'}
SL.update(c16.SL);SL.update(c17.SL);SL.update(c18.SL)
def fold(s):return s[3:] if s.startswith('pl-') else s[4:] if s.startswith('mod-') else SL.get(s,s)
NODES={};ORDER=[]
NODES['home']=dict(path=[],parent=None,group=None,children=[])
def walk(items,parent,path,g):
    for it in items:
        s,kids=(it,[]) if isinstance(it,str) else it
        NODES[s]=dict(path=path+[fold(s)],parent=parent,group=g,children=[]);NODES[parent]['children'].append(s);ORDER.append(s)
        walk(kids,s,path+[fold(s)],g)
for g,gt,gd,items in TREE:
    add('g-'+g,gt,gd,'');NODES['g-'+g]=dict(path=[GF.get(g,g)],parent='home',group=g,children=[]);ORDER.append('g-'+g)
    walk(items,'g-'+g,[GF.get(g,g)],g)
ORDER=['home']+ORDER
missing=[k for k in P if k not in NODES and k!='home' and not k.startswith('g-')]
assert not missing, missing
assert len(set(ORDER))==len(ORDER)
paths=['/'.join(NODES[k]['path']) for k in ORDER];assert len(set(paths))==len(paths)
def url(frm,to):
    d=len(NODES[frm]['path']);p='../'*d+'/'.join(NODES[to]['path'])
    return (p+'/' if NODES[to]['path'] else p)+'index.html'
def base(frm):return '../'*len(NODES[frm]['path'])
e=html.escape
def gcards(s):
    cards=''
    for c in NODES[s]['children']:
        kids=NODES[c]['children']
        sub=''.join(f'<li><a href="@@{k}">{e(P[k]["t"])}</a></li>' for k in kids)
        cards+=f'<div class="gcard"><h3><a href="@@{c}">{e(P[c]["t"])}</a></h3><p>{e(P[c]["d"])}</p>'+(f'<ul>{sub}</ul>' if sub else '')+'</div>'
    return f'<div class="gcards">{cards}</div>'
for g,gt,gd,items in TREE:
    P['g-'+g]['body']=f'<p class="lead">{e(gd)}.</p>'+c19.GROUP.get(g,'')+gcards('g-'+g)
for s in ['sitewide','content-manage','best','media','content-types','editing','search']:
    P[s]['body']+='<h2>Сторінки розділу</h2>'+gcards(s)
for k in P:
    P[k]['body']=re.sub(r'@@T:([\w\-]+)',lambda m:e(P[m[1]]['t']),P[k]['body'])
# ---------- головна ----------
hb=A['home']['body']
hero=re.search(r'<section class="hero[^"]*">.*?</section>',hb,re.S)[0]
cnt=len(ORDER)
hero=hero.replace('href="#logo-placement"','href="@@logo-placement"').replace('href="#how-to-use"','href="@@how-to-use"')
def tiles(keys):return '<div class="tiles">'+''.join(f'<a class="tile" href="@@{k}"><b>{e(P[k]["t"])}</b><small>{e(P[k]["d"])}</small></a>' for k in keys)+'</div>'
grp=''.join(f'<a class="tile" href="@@g-{g}"><b>{e(gt)}</b><small>{e(gd)}</small></a>' for g,gt,gd,_ in TREE)
P['home']=dict(t='Стайлгайд ХДУ',d='Огляд',body=hero+
'<h2 style="margin-top:0">Розділи гайда</h2><p>Шість розділів: початок роботи, створення контенту, керування сайтом, дизайн і бренд, підтримка і свій сайт у стилі ХДУ.</p><div class="tiles">'+grp+'</div>'+
'<h2>Логотип і бренд</h2><p>Найчастіші питання: куди ставити логотип, яку версію обрати, як підписати підрозділ.</p>'+tiles(['logo-placement','logo-versions','logo-units','colors'])+'<h2>Макети сторінок</h2><p>Сторінка кафедри, новина і освітня програма, зібрані з компонентів гайда.</p>'+tiles(['page-templates','page-layout'])+
'<h2>Свій сайт у стилі ХДУ</h2><p>Для студентів, які роблять сайт проєкту, конференції чи лабораторії: готовий шаблон з кольорами, шрифтами, шапкою і футером kspu.edu, публікація і передача університету.</p>'+tiles(['dev-start','dev-kit','dev-publish','dev-handover'])+'<h2>Створення контенту</h2>'+tiles(NODES['g-build']['children'])+
'<h2>Компоненти сторінки</h2><p>Готові блоки з живими прикладами і кодом.</p>'+tiles(NODES['components']['children'][:12])+
'<h2>Керування сайтом</h2>'+tiles(['header','menu','footer','unpublish','redirects','og-share'])+
'<div class="help"><div><h2 style="margin-top:0">Потрібна допомога?</h2><p>Питання щодо меню, футера, нових компонентів і логотипів підрозділів надсилайте вебмайстру: webmaster@ksu.ks.ua.</p></div><a class="btn-cta" href="@@checklist">Чекліст перед публікацією</a></div>')
# ---------- рендер ----------
def topnav(cur):
    curg=NODES[cur]['group'];o='<ul class="site-nav__list" id="main-menu">'
    for g,gt,gd,items in TREE:
        s='g-'+g
        sub=''.join(f'<li><a href="{url(cur,c)}"{" aria-current=page" if c==cur else ""}>{e(P[c]["t"])}</a></li>' for c in NODES[s]['children'])
        act=g==curg
        o+=(f'<li class="site-nav__item site-nav__item--has-children"><a href="{url(cur,s)}" class="{"site-nav__active" if act else ""}"{" aria-current=page" if cur==s else ""}>{e(gt)}</a>'
            f'<button type="button" class="site-nav__caret" aria-expanded="false" aria-label="Розгорнути {e(gt)}"></button>'
            f'<ul class="site-nav__dropdown"><li class="site-nav__all"><a href="{url(cur,s)}">Огляд розділу «{e(gt)}»</a></li>{sub}</ul></li>')
    return o+'</ul>'
def anc(s):
    a=[];x=s
    while x:a.append(x);x=NODES[x]['parent']
    return a[::-1]
def sidenav(cur):
    g=NODES[cur]['group']
    if not g:return ''
    gs='g-'+g;chain=anc(cur)
    def li(s,lvl):
        kids=NODES[s]['children'];open_=s in chain
        a=f'<a href="{url(cur,s)}"{" aria-current=page" if s==cur else ""}>{e(P[s]["t"])}</a>'
        sub=''
        if kids:
            sub=f'<ul{"" if open_ else " hidden"}>'+''.join(li(k,lvl+1) for k in kids)+'</ul>'
            a=f'<div class="sn__row">{a}<button class="sn__t" aria-expanded="{str(open_).lower()}" aria-label="Розгорнути: {e(P[s]["t"])}">{"–" if open_ else "+"}</button></div>'
        return f'<li class="lv{lvl}">{a}{sub}</li>'
    n=sum(1 for x in ORDER if NODES[x]['group']==g)
    tog=f'<button type="button" class="nav-menu__toggle" aria-expanded="false"><span class="nav-menu__toggle-ico" aria-hidden="true"></span><span class="nav-menu__toggle-lbl">{e(P[gs]["t"])}<small>{e(P[cur]["t"])}</small></span><span class="nav-menu__toggle-count">{n}</span><span class="nav-menu__toggle-chev" aria-hidden="true"></span></button>'
    return f'<nav class="side is-collapsible" aria-label="Розділ {e(P[gs]["t"])}">{tog}<div class="side__box"><a class="sn__head" href="{url(cur,gs)}"{" aria-current=page" if cur==gs else ""}>{e(P[gs]["t"])}</a><ul class="sn">'+''.join(li(c,2) for c in NODES[gs]['children'])+'</ul></div></nav>'
def crumbs(cur):
    a=anc(cur)
    return '<nav class="breadcrumbs" aria-label="Хлібні крихти"><ol>'+''.join(f'<li><a href="{url(cur,x)}">{e("Головна" if x=="home" else P[x]["t"])}</a></li>' for x in a[:-1])+f'<li aria-current="page">{e(P[cur]["t"])}</li></ol></nav>'
def fixlinks(body,cur):
    def r(m):
        k=m[1]
        if k.startswith('img/') or k.startswith('icons/') or k.startswith('starter/'):return base(cur)+k
        return url(cur,k)
    body=re.sub(r'@@([\w\-/\.]+)',r,body)
    def h(m):
        k=m[1];
        if k in NODES:return f'href="{url(cur,k)}"'
        if k=='main':return m[0]
        return m[0]
    parts=re.split(r'(<pre[\s\S]*?</pre>|<code[\s\S]*?</code>)',body)
    body=''.join(x if (x.startswith('<pre') or x.startswith('<code')) else re.sub(r'href="#([\w\-]+)"',h,x) for x in parts)
    body=body.replace('src="img/',f'src="{base(cur)}img/')
    return body
SEARCH=[dict(t=P[k]['t'],d=P[k]['d'],u='/'.join(NODES[k]['path'])+('/' if NODES[k]['path'] else '')+'index.html',g=(dict((g,gt) for g,gt,_,_ in TREE).get(NODES[k]['group'],''))) for k in ORDER]
FOOT='''<footer class="site-footer"><div class="site-footer__grid"><div class="site-footer__col site-footer__brand"><div class="site-footer__logo"><img src="{b}img/logo-main-color.webp" alt="" width="60" height="60" loading="lazy"><span>Херсонський<br>державний університет</span></div><p class="site-footer__tagline">Розширена редакція стайлгайду сайту ХДУ: правила брендбука і стайлгайду kspu.edu, розгорнуті в покроковий довідник для редакторів.</p><p class="site-footer__label">Статус</p><p>Навчальний проєкт. Правила з позначкою «Розширення» є пропозиціями і потребують затвердження.</p></div><div class="site-footer__col"><h2>Розділи гайда</h2><ul>{secs}</ul></div><div class="site-footer__col"><h2>Часто потрібне</h2><ul><li><a href="{u_place}">Розміщення логотипа</a></li><li><a href="{u_colors}">Кольори</a></li><li><a href="{u_header}">Шапка сайту</a></li><li><a href="{u_footer}">Футер</a></li><li><a href="{u_check}">Чекліст перед публікацією</a></li></ul></div><div class="site-footer__col"><h2>Офіційні джерела</h2><ul><li><a href="https://kspu.edu/styleguide" rel="noopener">Стайлгайд kspu.edu</a></li><li><a href="https://kspu.edu/About/Identity" rel="noopener">Фірмовий стиль університету</a></li></ul></div><div class="site-footer__col"><h2>Підтримка</h2><ul><li><a href="mailto:webmaster@ksu.ks.ua">webmaster@ksu.ks.ua</a></li><li><a href="{u_faq}">Питання і відповіді</a></li><li><a href="{u_feedback}">Зворотний зв'язок</a></li></ul></div></div><div class="site-footer__policies"><a href="{u_pbrand}">Бренд і логотипи</a><a href="{u_pcopy}">Авторське право</a><a href="{u_ppriv}">Персональні дані</a><a href="{u_pa11y}">Доступність</a><a href="{u_psec}">Безпека</a></div><div class="site-footer__bottombar"><span>Стайлгайд ХДУ, розширена редакція · 2026</span><span class="site-footer__fact"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"></rect><path d="m3 7 9 6 9-6"></path></svg> <a href="mailto:webmaster@ksu.ks.ua">webmaster@ksu.ks.ua</a></span><span class="site-footer__social"><a href="https://www.facebook.com/khersonstateuniversity/" rel="noopener" aria-label="Facebook" title="Facebook"><svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path d="M13.5 21v-7h2.4l.4-3h-2.8V9.1c0-.9.3-1.5 1.6-1.5h1.3V4.9c-.3 0-1.1-.1-2-.1-2 0-3.4 1.2-3.4 3.5V11H8.5v3H11v7h2.5Z"/></svg></a><a href="https://instagram.com/kherson_state_university" rel="noopener" aria-label="Instagram" title="Instagram"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r="1" fill="currentColor" stroke="none"/></svg></a><a href="https://t.me/ksuniver" rel="noopener" aria-label="Telegram" title="Telegram"><svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path d="m21.9 4.3-3 15.1c-.2 1-.8 1.2-1.6.8l-4.5-3.3-2.2 2.1c-.2.2-.4.4-.9.4l.3-4.6L18.5 7c.4-.3-.1-.5-.6-.2L7.6 13.3l-4.4-1.4c-1-.3-1-1 .2-1.4l17.2-6.6c.8-.3 1.5.2 1.3.4Z"/></svg></a><a href="https://www.youtube.com/KSU1917/" rel="noopener" aria-label="YouTube" title="YouTube"><svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path d="M23 12s0-3.9-.5-5.6c-.3-1-1.1-1.8-2.1-2C18.6 4 12 4 12 4s-6.6 0-8.4.4c-1 .3-1.8 1-2.1 2C1 8.2 1 12 1 12s0 3.9.5 5.6c.3 1 1.1 1.8 2.1 2 1.8.4 8.4.4 8.4.4s6.6 0 8.4-.4c1-.3 1.8-1 2.1-2 .5-1.7.5-5.6.5-5.6ZM9.8 15.5v-7l6 3.5-6 3.5Z"/></svg></a><a href="https://www.linkedin.com/school/kherson-state-university" rel="noopener" aria-label="LinkedIn" title="LinkedIn"><svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path d="M6.5 8.5H3.8V21h2.7V8.5ZM5.1 7.3a1.6 1.6 0 1 0 0-3.3 1.6 1.6 0 0 0 0 3.3ZM21 13.9c0-3-1.6-4.4-3.8-4.4-1.7 0-2.5 1-3 1.6V8.5h-2.7V21h2.7v-6.2c0-1.6.9-2.5 2.1-2.5 1.2 0 1.9.8 1.9 2.5V21H21v-7.1Z"/></svg></a></div></footer>'''

# ---- порядок заголовків: без стрибків рівня (WCAG 1.3.1, axe heading-order) ----
from bs4 import BeautifulSoup
_DEMO={'demo__view','mock','tpl','phone','e404','lk','m-ft','hb-bento','ksu-event','ksu-banner','news-item','media-row','edu-program'}
def fix_headings(body,start=1):
    soup=BeautifulSoup(body,'html.parser')
    offs=[0]
    for l in body.split('\n'): offs.append(offs[-1]+len(l)+1)
    edits=[];prev=start
    for h in soup.find_all(re.compile(r'^h[1-6]$')):
        lv=int(h.name[1])
        if lv<=prev+1: prev=lv;continue
        new=prev+1;pos=offs[h.sourceline-1]+h.sourcepos
        demo=any(set(a.get('class') or [])&_DEMO for a in h.parents if getattr(a,'name',None) and a.name!='[document]')
        edits.append((pos,lv,new,demo));prev=new
    for pos,lv,new,demo in sorted(edits,reverse=True):
        assert body[pos:pos+3]==f'<h{lv}',body[pos:pos+20]
        if demo:
            body=body[:pos+3]+f' aria-level="{new}"'+body[pos+3:]
        else:
            end=body.index(f'</h{lv}>',pos)
            body=body[:end]+f'</h{new}>'+body[end+5:]
            tag=body[pos:body.index('>',pos)+1]
            if 'class="' in tag: ntag=tag.replace(f'<h{lv}',f'<h{new}',1).replace('class="',f'class="is-h{lv} ',1)
            else: ntag=f'<h{new} class="is-h{lv}"'+tag[3:]
            body=body[:pos]+ntag+body[pos+len(tag):]
    return body
TPL=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tpl.html'),encoding='utf-8').read()
# версія ресурсів, щоб браузер не брав старі style.css / app.js з кешу після оновлення
import hashlib as _hl,glob as _gl
_here=os.path.dirname(os.path.abspath(__file__))
_h=_hl.sha1()
for _f in sorted([os.path.join(OUT,x) for x in ('style.css','kspu-official.css','app.js')]+_gl.glob(os.path.join(_here,'*.py'))+[os.path.join(_here,'pages.html'),os.path.join(_here,'tpl.html')]):
    _h.update(open(_f,'rb').read())
VER=_h.hexdigest()[:8]
for _a in ('style.css','kspu-official.css','search.js','app.js'):
    TPL=TPL.replace('{{BASE}}'+_a+'"','{{BASE}}'+_a+'?v='+VER+'"')
for i,k in enumerate(ORDER):
    p=P[k];b=base(k)
    body=fix_headings(fixlinks(p['body'],k))
    if k=='home':
        head=''
    else:
        head=crumbs(k)+f'<h1>{e(p["t"])}</h1>'
    pr=ORDER[i-1] if i>0 else None;nx=ORDER[i+1] if i+1<len(ORDER) else None
    pager=(f'<a href="{url(k,pr)}"><small>← Назад</small>{e(P[pr]["t"])}</a>' if pr else '<span></span>')+(f'<a class="nx" href="{url(k,nx)}"><small>Далі →</small>{e(P[nx]["t"])}</a>' if nx else '')
    rel=''
    if k!='home' and not k.startswith('g-'):
        par=NODES[k]['parent'];sib=[x for x in (NODES[k]['children'] or [c for c in NODES[par]['children'] if c!=k])][:4]
        if sib:rel=f'<section class="related"><h2>{"У цьому розділі" if NODES[k]["children"] else "Пов\'язані теми"}</h2><div class="rel">'+''.join(f'<a href="{url(k,x)}">{e(P[x]["t"])}<small>{e(P[x]["d"])}</small></a>' for x in sib)+'</div></section>'
    side=sidenav(k)
    secs=''.join(f'<li><a href="{url(k,"g-"+g)}">{e(gt)}</a></li>' for g,gt,_,_ in TREE)
    title='Стайлгайд ХДУ — розширена редакція' if k=='home' else f'{p["t"]} — Стайлгайд ХДУ'
    out=TPL.replace('{{TITLE}}',e(title)).replace('{{DESC}}',e(p['d'])).replace('{{BASE}}',b).replace('{{HOME}}',url(k,'home')).replace('{{TOPNAV}}',topnav(k)).replace('{{SIDE}}',side).replace('{{LAYOUT}}','wrap' if side else 'wrap wrap--full').replace('{{HEAD}}',head).replace('{{BODY}}',body).replace('{{REL}}',rel).replace('{{PAGER}}',pager).replace('{{FOOT}}',FOOT.format(b=b,secs=secs,u_place=url(k,'logo-placement'),u_colors=url(k,'colors'),u_header=url(k,'header'),u_footer=url(k,'footer'),u_check=url(k,'checklist'),u_faq=url(k,'faq'),u_feedback=url(k,'feedback'),u_pbrand=url(k,'pol-brand'),u_pcopy=url(k,'pol-copyright'),u_ppriv=url(k,'pol-privacy'),u_pa11y=url(k,'a11y'),u_psec=url(k,'pol-security')))
    path=os.path.join(OUT,*NODES[k]['path'],'index.html');os.makedirs(os.path.dirname(path),exist_ok=True)
    open(path,'w',encoding='utf-8').write(out)
open(os.path.join(OUT,'search.js'),'w',encoding='utf-8').write('window.KSU_PAGES='+json.dumps(SEARCH,ensure_ascii=False)+';')
print('starter',len(starter.build()));print('pages',len(ORDER));print('depth3',sum(1 for k in ORDER if len(NODES[k]['path'])==3))
