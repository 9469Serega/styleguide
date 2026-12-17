"""Розширення 2026-12, пункт 2: нові компоненти, яких немає на kspu.edu.
Кожен з живим прикладом, станами, темною темою, видом на телефоні, кодом і правилами.
Стилі в ../ksu-ext.css, поведінка в ../ksu-ext.js."""
import re
from c_lib import *
from c9 import facts

COMP=[]  # slugs у порядку для дерева
SL={}
PROPOSAL=note('Цього компонента немає в <code>site.css</code> kspu.edu. Це пропозиція розширення: стилі лежать у <code>ksu-ext.css</code>, поведінка в <code>ksu-ext.js</code>, усі кольори беруться з токенів kspu.edu, тому компонент однаково працює в світлій і темній темі. Щоб він з\'явився на kspu.edu, його має додати вебмайстер.')
def pretty(h):
    h=re.sub(r'(<(?:li|div|button|section|tr|h\d|p|figure|ol|ul|label|input|fieldset|table|thead|tbody|blockquote|figcaption|select|textarea|form|dl|dt|dd|caption|svg|a class)[ >])',r'\n\1',h)
    return '\n'.join(l for l in h.split('\n') if l.strip()).strip()
def phone(inner):return f'<div class="ksu-phone"><div class="ksu-phone__screen">{inner}</div></div>'
def states(*items):return '<div class="ksu-states">'+''.join(f'<figure>{h}<figcaption>{c}</figcaption></figure>' for c,h in items)+'</div>'
def comp(slug,t,d,ld,fx,make,st=None,when=None,anatomy=None,rules_=(),a11y=(),errs_=(),howto=(),see_=(),extra='',fold=None,dark=True,mobile=True,demo_t='Приклад'):
    COMP.append(slug)
    if fold:SL[slug]=fold
    b=B_NEW+lead(ld)+facts(fx)+PROPOSAL
    b+=h2(demo_t+' '+B_NEW)+demo('Живий приклад',make('a'),pretty(make('code')))
    if anatomy:b+=h2('З чого складається '+B_NEW)+table(['Частина','Клас','Що в ній'],anatomy)
    if st:b+=h2('Стани '+B_NEW)+'<p>Кожен стан показано статично, щоб його було видно без наведення миші. Фокус з клавіатури завжди помітний: помаранчева рамка 3 px кольору <code>--cta</code>.</p>'+demo('Усі стани',st)
    if dark:b+=h2('Темна тема '+B_NEW)+'<p>Той самий компонент у темній темі kspu.edu (<code>html.admin-dark</code>). Нічого не перефарбовано вручну: змінились лише токени.</p>'+demo('Темна тема',f'<div class="ksu-dark" style="padding:18px;border-radius:12px">{make("d")}</div>')
    if mobile:b+=h2('На телефоні '+B_NEW)+'<p>Ширина 360 px. Компонент перебудовується за шириною блоку, у якому стоїть, а не всього вікна, тому так само поводиться і у вузькій бічній колонці.</p>'+demo('Телефон, 360 px',phone(make('m')))
    if when:b+=h2('Коли використовувати '+B_NEW)+table(['Ситуація','Що брати'],when)
    if rules_:b+=h2('Правила '+B_NEW)+rules(*rules_)
    if a11y:b+=h2('Доступність '+B_NEW)+ul(*a11y)
    if howto:b+=h2('Як вставити на сторінку '+B_NEW)+steps(*howto)
    if errs_:b+=h2('Типові помилки '+B_NEW)+table(['Не так','Так'],errs_)
    b+=extra
    if see_:b+=see(*see_)
    page(slug,t,d,b)

ICO={'search':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>',
'cal':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>',
'warn':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 3 2 21h20L12 3Z"/><path d="M12 10v5M12 18h.01"/></svg>',
'doc':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M6 2h9l5 5v15H6z"/><path d="M14 2v6h6"/></svg>'}
PORT='@@img/portrait.svg'

# ---------------- 1. Вкладки ----------------
def tabs(s,sel=0,dis=False,hover=None):
    T=[('Бакалавр','4 освітні програми',4),('Магістр','3 освітні програми',3),('Доктор філософії','1 освітня програма',1)]
    if dis:T.append(('Аспірантура заочна','Набір не оголошено',0))
    o=f'<div class="ksu-tabs"><div class="ksu-tabs__list" role="tablist" aria-label="Рівень освіти">'
    for i,(n,_,c) in enumerate(T):
        a=' disabled' if dis and i==3 else ''
        cl=' is-hover' if hover==i else ''
        o+=f'<button class="ksu-tabs__tab{cl}" role="tab" id="tb-{s}-{i}" aria-controls="tp-{s}-{i}" aria-selected="{"true" if i==sel else "false"}" tabindex="{0 if i==sel else -1}"{a}>{n}<span class="ksu-tabs__count">{c}</span></button>'
    o+='</div>'
    for i,(n,txt,c) in enumerate(T):
        o+=f'<div class="ksu-tabs__panel" role="tabpanel" id="tp-{s}-{i}" aria-labelledby="tb-{s}-{i}" tabindex="0"{"" if i==sel else " hidden"}><p><b>{n}.</b> {txt}. Тут стоїть звичайний вміст: список програм, таблиця або текст.</p></div>'
    return o+'</div>'
def tlist(*a,**k):
    h=tabs(*a,**k);return h[:h.index('</div>')+6]+'</div>'
comp('ksu-tabs','Вкладки','Перемикання між кількома частинами одного вмісту без переходу на іншу сторінку',
'Розширена версія короткого прикладу зі сторінки <a href="@@accordion">Акордеон і вкладки</a>. Вкладки ховають частини вмісту, які відвідувач не читає одночасно: рівні освіти, роки архіву, мови програми. Видно одну частину, решта на сусідніх вкладках.',
[('Коли','2–5 рівноцінних частин одного вмісту, які не треба порівнювати поруч','new'),('Не для','Послідовних кроків, головного вмісту сторінки, навігації між сторінками','new'),('Клавіатура','Tab заходить у вкладки, ← → перемикають, Home і End на першу і останню','new'),('Клас','<code>.ksu-tabs</code>, ролі tablist, tab, tabpanel','new')],
lambda s:tabs(s),
st=states(('Звичайна',tlist('s1',sel=1)),('Наведення',tlist('s2',sel=1,hover=0)),('Вимкнена',tlist('s3',dis=True))),
anatomy=[['Рядок вкладок','<code>.ksu-tabs__list</code>, role="tablist"','Кнопки вкладок; на вузькому екрані переносяться в рядки, а не ховаються'],['Вкладка','<code>.ksu-tabs__tab</code>, role="tab"','Коротка назва 1–3 слова і, за потреби, лічильник'],['Лічильник','<code>.ksu-tabs__count</code>','Скільки елементів усередині; не обовʼязковий'],['Активна смуга','border-bottom 3 px <code>--cta</code>','Показує вибрану вкладку'],['Панель','<code>.ksu-tabs__panel</code>, role="tabpanel"','Вміст вибраної вкладки']],
when=[['Бакалавр / магістр / PhD на сторінці кафедри','Вкладки'],['Програма конференції по днях','Вкладки з днями або <a href="@@ksu-program">Програма події</a> з днями один під одним, якщо днів 1–2'],['Питання і відповіді','<a href="@@accordion">Акордеон</a>: відвідувач відкриває кілька питань одночасно'],['Кроки вступу по черзі','<a href="@@ksu-stepper">Етапи процесу</a>'],['Розділи сайту','Меню, не вкладки']],
rules_=('Від 2 до 5 вкладок. Більше не вміщується на телефоні: вкладки переносяться в кілька рядків і їх важко розрізнити.','Назва вкладки 1–3 слова, без дієслів: «Магістр», а не «Подивитися магістратуру».','Вкладки рівноцінні. Найважливіше ставте першим: перша вкладка відкрита при завантаженні.','Не ховайте у вкладки те, що всі мають побачити: дедлайни, контакти, умови вступу.','Лічильник ставте тільки там, де він допомагає обрати (кількість програм, новин).','Вкладка без вмісту вимикається (атрибут <code>disabled</code>) або прибирається, але не веде на порожню панель.'),
a11y=('Розмітка за WAI-ARIA Tabs: <code>role="tablist"</code>, <code>role="tab"</code> з <code>aria-selected</code> і <code>aria-controls</code>, <code>role="tabpanel"</code> з <code>aria-labelledby</code>.','Тільки вибрана вкладка має <code>tabindex="0"</code>, решта -1. Між вкладками рухаються стрілками, як у звичайному застосунку.','Панель має <code>tabindex="0"</code>, щоб з клавіатури потрапити у вміст, навіть якщо в ньому немає посилань.','Скринрідер читає «вкладка, 2 з 3, вибрано». Тому не пишіть «вкладка» в самій назві.','Без JavaScript видно лише першу панель. Якщо вміст критичний, дублюйте його посиланнями на окремі сторінки.'),
howto=('У режимі «Код» модуля HtmlText вставте розмітку з прикладу.','Замініть назви вкладок і вміст панелей. Ідентифікатори <code>tb-…</code> і <code>tp-…</code> мають бути унікальними на сторінці.','Збережіть і перевірте з клавіатури: Tab, потім стрілки.','Якщо ksu-ext.js ще не підключено на kspu.edu, попросіть вебмайстра. Без нього працює тільки перша вкладка.'),
errs_=[['10 вкладок у рядку','До 5; решту на окремі сторінки'],['Вкладки як головне меню розділу','Меню і бічна колонка'],['Дедлайн вступу на третій вкладці','Дедлайн над вкладками, у <a href="@@ksu-countdown">відліку</a>'],['Назва «Натисніть тут для магістрів»','«Магістр»']],
see_=(('accordion','Акордеон'),('ksu-chips','Фільтри-чипи'),('ksu-program','Програма події')),fold='tabs')

# ---------------- 2. Фільтри-чипи ----------------
NEWS=[('Конференція з цифрових технологій','science event'),('Набір на магістратуру 2027','admission'),('Студентський науковий гурток стартує','science students'),('Перелік документів для вступу','admission'),('Волонтерська акція факультету','students event')]
def chips(s,f=True,pressed=('all',),hover=None,dis=None):
    T=[('all','Усі'),('admission','Вступ'),('science','Наука'),('event','Події'),('students','Студентам')]
    o=f'<div><ul class="ksu-chips" aria-label="Фільтр новин"{f" data-ksu-filter=#fl-{s}" if f else ""}>'
    for k,n in T:
        cl=' is-hover' if hover==k else ''
        o+=f'<li><button type="button" class="ksu-chip{cl}" data-tag="{k}" aria-pressed="{"true" if k in pressed else "false"}"{" disabled" if dis==k else ""}>{n}</button></li>'
    o+='</ul>'
    if f:o+=f'<p class="ksu-chips__result" aria-live="polite"></p><ul id="fl-{s}" style="list-style:none;margin:0;padding:0;display:grid;gap:.4rem">'+''.join(f'<li class="ksu-filter-item" data-tags="{tg}" style="padding:.55rem .75rem;border:1px solid var(--outline-variant);border-radius:8px;background:var(--surface-container-lowest)">{n}</li>' for n,tg in NEWS)+'</ul>'
    return o+'</div>'
comp('ksu-chips','Фільтри-чипи','Кнопки-мітки, що звужують список новин, подій чи документів',
'Чипи дають відвідувачу швидко відфільтрувати довгий список за темою. Можна вибрати кілька чипів одразу: показуються елементи з будь-якою з вибраних міток.',
[('Коли','Список від 10 елементів з 3–8 темами','new'),('Вибір','Кілька чипів одночасно; «Усі» скидає вибір','new'),('Результат','Під чипами рядок «Показано: N з M», його озвучує скринрідер','new'),('Клас','<code>.ksu-chips</code>, <code>.ksu-chip</code>, <code>data-ksu-filter</code>','new')],
lambda s:chips(s.replace('code','c')),
st=states(('Звичайний',chips('x1',False,pressed=())),('Наведення',chips('x2',False,pressed=(),hover='science')),('Вибраний',chips('x3',False,pressed=('admission','event'))),('Вимкнений',chips('x4',False,pressed=('all',),dis='students'))),
anatomy=[['Набір чипів','<code>ul.ksu-chips</code> з <code>data-ksu-filter="#id-списку"</code>','Підпис aria-label пояснює, що фільтрується'],['Чип','<code>button.ksu-chip</code>, <code>aria-pressed</code>','Мітка 1–2 слова; вибраний має галочку і заливку <code>--primary-container</code>'],['Результат','<code>.ksu-chips__result</code>, aria-live','Скільки показано'],['Елемент списку','<code>.ksu-filter-item</code> з <code>data-tags</code>','Мітки через пробіл']],
when=[['Новини факультету за темами','Чипи над стрічкою'],['Документи за типом (накази, положення, звіти)','Чипи або <a href="@@ct-registry">реєстр документів</a> з фільтрами kspu.edu'],['Вибір одного з двох варіантів','Вкладки або перемикач, не чипи'],['Понад 10 тем','Випадний список або пошук']],
rules_=('Від 3 до 8 чипів. Першим завжди «Усі».','Мітки однієї природи: тільки теми або тільки типи, не змішуйте «Наука» і «2026».','Мітка 1–2 слова з великої літери, без емодзі.','Після вибору список оновлюється одразу, без кнопки «Застосувати».','Якщо за фільтром нічого немає, показуйте <a href="@@ksu-empty">порожній стан</a> з кнопкою «Скинути фільтр».'),
a11y=('Чип це кнопка з <code>aria-pressed</code>, а не посилання і не прапорець без підпису.','Вибраний стан видно не тільки кольором: є галочка.','Кількість результатів у <code>aria-live="polite"</code>, щоб незрячий почув, що список змінився.','Висота чипа 36 px, ціль натискання не менша за 24 px (WCAG 2.5.8).'),
errs_=[['Чипи-посилання на інші сторінки','Звичайні посилання або меню'],['15 чипів у три рядки','До 8, решту в пошук'],['Вибір видно лише зміною кольору','Колір і галочка'],['Порожній список без пояснення','Порожній стан «Нічого не знайдено» і «Скинути фільтр»']],
see_=(('ksu-tabs','Вкладки'),('ksu-empty','Порожні стани'),('news-archive','Архів новин')),fold='chips')

# ---------------- 3. Програма події ----------------
def program(s,now=False):
    R=[('09:30–10:00','Реєстрація учасників','Фоє головного корпусу','break'),('10:00–10:20','Відкриття конференції','Ректор ХДУ · актова зала',''),('10:20–11:40','Пленарне засідання: цифрові технології в освіті','Модератор: декан факультету · актова зала','now' if now else ''),('11:40–12:00','Кава-брейк','','break'),('12:00–14:00','Секція 1. Штучний інтелект у навчанні','Аудиторія 214 · онлайн-трансляція','')]
    o=f'<div class="ksu-program"><h3 class="ksu-program__day">День 1 · 15 травня 2027, четвер</h3><ol class="ksu-program__list">'
    for tm,ti,me,k in R:
        cls=' ksu-program__item--break' if k=='break' else ' ksu-program__item--now' if k=='now' else ''
        tag='<span class="ksu-program__tag">Зараз</span>' if k=='now' else ('<span class="ksu-program__tag">Онлайн</span>' if 'онлайн' in me else '')
        o+=f'<li class="ksu-program__item{cls}"><span class="ksu-program__time"><time>{tm}</time></span><div><p class="ksu-program__title">{ti}{tag}</p>'+(f'<p class="ksu-program__meta">{me}</p>' if me else '')+'</div></li>'
    return o+'</ol></div>'
comp('ksu-program','Програма події','Розклад конференції, олімпіади чи дня відкритих дверей по годинах',
'Програма показує, що, коли і де відбувається. Відвідувач шукає в ній час своєї секції і аудиторію, тому час стоїть першим і виділений.',
[('Коли','Подія з кількома пунктами за день: конференція, олімпіада, день відкритих дверей','new'),('Порядок','Час → назва → місце і ведучий','new'),('Перерви','Окремим рядком сірого кольору','new'),('Клас','<code>.ksu-program</code>','new')],
lambda s:program(s),
st=states(('Під час події: пункт «Зараз»',program('n',now=True))),
anatomy=[['День','<code>.ksu-program__day</code>','Дата і день тижня, заголовок рівня 3'],['Пункт','<code>.ksu-program__item</code>','Час, назва, місце'],['Час','<code>time</code> у <code>.ksu-program__time</code>','Формат 10:00–10:20, тире без пробілів'],['Перерва','<code>--break</code>','Реєстрація, кава-брейк, обід'],['Поточний пункт','<code>--now</code>, мітка «Зараз»','Під час трансляції'],['Мітка','<code>.ksu-program__tag</code>','Онлайн, англійською, для школярів']],
when=[['1–2 дні програми','Дні один під одним'],['3 і більше днів','Кожен день на <a href="@@ksu-tabs">вкладці</a>'],['Розклад занять на тиждень','<a href="@@ksu-schedule">Розклад</a>'],['Одна подія з однією датою','<a href="@@card-event">Картка події</a>']],
rules_=('Час у 24-годинному форматі: 09:30, не 9.30 і не 9:30 am.','Діапазон через коротке тире без пробілів: 10:00–10:20.','Місце завжди повне: корпус і аудиторія або «онлайн» з посиланням на трансляцію.','Імена доповідачів у форматі «Ім\'я Прізвище, посада», без скорочень наукових ступенів у дужках.','Програма текстом, не картинкою афіші: так її знайде пошук і прочитає скринрідер.','Після події лишіть програму, додавши посилання на запис і матеріали.'),
a11y=('Список <code>ol</code>: скринрідер скаже кількість пунктів.','Час у <code>&lt;time&gt;</code>; для повної дати додайте <code>datetime</code>.','Пункт «Зараз» позначено текстом, а не тільки кольором.'),
errs_=[['Програма PDF-афішею','Текстом, афіша як ілюстрація'],['«10.00-10.20» дефісом і крапками','«10:00–10:20»'],['«Ауд. 2-14»','«Аудиторія 214, корпус 1»'],['Перерви тим самим стилем, що й доповіді','Окремий сірий рядок']],
see_=(('ksu-speakers','Спікери'),('ksu-countdown','Відлік і дедлайн'),('ct-event','Сторінка події')),fold='event-program')

# ---------------- 4. Розклад ----------------
def sched(s):
    return ('<table class="ksu-schedule"><caption>Консультації кафедри, весняний семестр 2027</caption><thead><tr><th scope="col">Час</th><th scope="col">Викладач</th><th scope="col">Дисципліна</th><th scope="col">Де</th></tr></thead><tbody>'
    '<tr><th scope="row">Пн 14:00</th><td data-label="Викладач">Олена Коваль</td><td data-label="Дисципліна">Бази даних</td><td data-label="Де">Ауд. 214<small>або Google Meet</small></td></tr>'
    '<tr class="is-today"><th scope="row">Ср 12:30</th><td data-label="Викладач">Андрій Мельник</td><td data-label="Дисципліна">Вебтехнології</td><td data-label="Де">Ауд. 305</td></tr>'
    '<tr><th scope="row">Чт 10:00</th><td data-label="Викладач">Ірина Бондар</td><td data-label="Дисципліна" class="is-cancel">Алгоритми</td><td data-label="Де">Скасовано 20.03 <small>перенесено на пт 10:00</small></td></tr>'
    '</tbody></table>')
comp('ksu-schedule','Розклад','Консультації, приймальні години, графік роботи служби',
'Таблиця розкладу для повторюваних подій тижня. На телефоні рядки перетворюються на картки з підписами, тому таблицю не треба гортати вбік.',
[('Коли','Повторювані події тижня: консультації, прийом, графік бібліотеки','new'),('Сьогодні','Рядок поточного дня виділено <code>.is-today</code>','new'),('Скасовано','Закреслення + текст причини і нової дати','new'),('Телефон','Кожен рядок стає карткою з підписами з <code>data-label</code>','new')],
lambda s:sched(s),
anatomy=[['Підпис','<code>caption</code>','Що це за розклад і на який період'],['Рядок','<code>tr</code>, перша клітинка <code>th scope="row"</code>','День і час'],['Сьогодні','<code>tr.is-today</code>','Заливка <code>--primary-container</code>'],['Скасовано','<code>td.is-cancel</code> + текст','Закреслення і пояснення'],['Підпис на телефоні','<code>data-label</code> у кожній <code>td</code>','Назва стовпця']],
when=[['Розклад занять усього факультету','Посилання на офіційний розклад університету, не копія'],['Консультації кафедри','Розклад'],['Графік роботи служби','Розклад або просто текст «Пн–Пт 9:00–17:00», якщо рядок один'],['Програма одноразової події','<a href="@@ksu-program">Програма події</a>']],
rules_=('Не копіюйте весь розклад занять: дайте посилання на офіційне джерело, щоб не було двох версій.','Перший стовпець завжди час або день.','Скасування позначайте і закресленням, і текстом: «Скасовано 20.03, перенесено на пт 10:00».','У підписі таблиці вказуйте період: «весняний семестр 2027».','Не більше 5 стовпців, інакше на телефоні картка стає задовгою.'),
a11y=('Справжня таблиця з <code>caption</code>, <code>th scope</code>: скринрідер зачитує заголовки до кожної клітинки.','На телефоні заголовки стовпців приховано візуально, але не для скринрідера; підписи беруться з <code>data-label</code>.','Сьогоднішній рядок виділено кольором фону; для скринрідера достатньо дня в першій клітинці.'),
errs_=[['Розклад скриншотом з Excel','Таблиця HTML'],['Таблиця на 9 стовпців','До 5 стовпців'],['Скасоване заняття просто прибрали','Залиште рядок із позначкою'],['Без періоду дії','Підпис «весняний семестр 2027»']],
see_=(('tables','Таблиці'),('ksu-program','Програма події'),('contacts-info','Контакти і графік')),fold='schedule')

# ---------------- 5. Спікери ----------------
def speakers(s):
    P_=[('Олена Коваль','Професор кафедри комп\'ютерних наук, ХДУ','Штучний інтелект в оцінюванні'),('Andrew Miller','Associate Professor, University of Example','Open data in education'),('Ірина Бондар','Аспірантка, ХДУ','Цифрові сліди студентів')]
    return '<ul class="ksu-speakers">'+''.join(f'<li class="ksu-speaker"><img class="ksu-speaker__photo" src="{PORT}" alt="" width="96" height="96"><p class="ksu-speaker__name">{n}</p><p class="ksu-speaker__role">{r}</p><p class="ksu-speaker__topic">«{t}»</p></li>' for n,r,t in P_)+'</ul>'
comp('ksu-speakers','Спікери','Доповідачі конференції, журі олімпіади, гості події',
'Картки спікерів для сторінки події. Це не склад підрозділу: для викладачів кафедри є офіційна <a href="@@card-person">картка персони</a>.',
[('Коли','Гості й доповідачі події, журі, ментори','new'),('Фото','Квадратне 400×400 px, обличчя по центру, показ 96 px у колі','new'),('Порядок','Ім\'я → посада і установа → тема виступу','new'),('Клас','<code>.ksu-speakers</code>, <code>.ksu-speaker</code>','new')],
lambda s:speakers(s),
anatomy=[['Сітка','<code>ul.ksu-speakers</code>','Автоматично 1–4 картки в рядку'],['Фото','<code>.ksu-speaker__photo</code>','Кругле 96 px; alt порожній, бо ім\'я поруч'],['Ім\'я','<code>.ksu-speaker__name</code>','Ім\'я Прізвище, мовою оригіналу'],['Посада','<code>.ksu-speaker__role</code>','Посада, установа'],['Тема','<code>.ksu-speaker__topic</code>','Назва доповіді в лапках «»']],
when=[['Доповідачі конференції','Спікери'],['Склад кафедри','<a href="@@card-person">Картка персони</a> (офіційна <code>.person-card</code>)'],['Сторінка ректора чи декана','<a href="@@ct-leader">Сторінка керівника</a>']],
rules_=('Фото одного стилю для всіх: однаковий кадр по плечі, нейтральний фон.','Немає фото: ставте нейтральний силует, а не логотип ХДУ.','Іноземні імена латиницею, як пишуть самі спікери.','Посада без скорочень: «професор», не «проф.».','Не більше 12 карток на сторінці; решту на окрему сторінку «Усі спікери».'),
a11y=('Список <code>ul</code>, тому скринрідер скаже кількість спікерів.','Фото декоративне (<code>alt=""</code>), бо ім\'я написано текстом поруч.','Для англомовних імен у українській сторінці додайте <code>lang="en"</code>.'),
errs_=[['Фото різної форми і кадру','Один кадр, коло 96 px'],['«Д.т.н., проф. Коваль О.»','«Олена Коваль, професор кафедри…»'],['Логотип ХДУ замість фото','Нейтральний силует']],
see_=(('card-person','Картка персони'),('ksu-program','Програма події')),fold='speakers')

# ---------------- 6. Відлік ----------------
def countdown(s,state=''):
    dl={'':'2027-07-31T18:00:00+03:00','soon':'','closed':'2020-01-01T00:00:00+02:00'}[state]
    vals={'':('47','6','12'),'soon':('2','9','41'),'closed':('0','0','0')}[state]
    cls={'':'','soon':' ksu-countdown--soon','closed':' ksu-countdown--closed'}[state]
    attr=f' data-deadline="{dl}"' if dl else ''
    btn='' if state=='closed' else '<a class="btn-cta" href="#">Подати заявку</a>'
    stt='Реєстрацію закрито' if state=='closed' else 'До кінця реєстрації'
    return (f'<div class="ksu-countdown{cls}"{attr} role="timer" aria-live="off"><p class="ksu-countdown__title"><span class="ksu-countdown__state">{stt}</span><small>Прийом заяв на магістратуру до 31 липня 2027, 18:00</small></p>'
            f'<ul class="ksu-countdown__units"><li><b>{vals[0]}</b><span>днів</span></li><li><b>{vals[1]}</b><span>годин</span></li><li><b>{vals[2]}</b><span>хвилин</span></li></ul>{btn}</div>')
comp('ksu-countdown','Відлік і дедлайн','Скільки лишилось до кінця реєстрації, вступу чи початку події',
'Смуга з відліком нагадує про важливий термін. Дата завжди написана й текстом, тому відлік лише підсилює її, а не замінює.',
[('Коли','Один найважливіший термін сторінки: кінець вступу, реєстрації, подання робіт','new'),('Стани','Звичайний → «скоро» (менше 3 днів) → «закрито»','new'),('Оновлення','Раз на 30 секунд; секунд немає, щоб не відволікати','new'),('Клас','<code>.ksu-countdown</code>, атрибут <code>data-deadline</code> з часовим поясом','new')],
lambda s:countdown(s),
st=states(('Звичайний',countdown('x')),('Менше 3 днів',countdown('y','soon')),('Термін минув',countdown('z','closed'))),
anatomy=[['Підпис','<code>.ksu-countdown__title</code>','Що закінчується і повна дата текстом'],['Лічильник','<code>.ksu-countdown__units</code>','Дні, години, хвилини'],['Кнопка','<code>.btn-cta</code>','Головна дія: подати, зареєструватися'],['Дата','<code>data-deadline</code>','ISO з поясом, напр. 2027-07-31T18:00:00+03:00']],
when=[['Кінець вступної кампанії на лендингу','Відлік угорі'],['Кілька дедлайнів','Таблиця дат або <a href="@@ksu-stepper">етапи</a>, відлік лише для найближчого'],['Новина про подію','Дата текстом, без відліку']],
rules_=('Один відлік на сторінці.','Повна дата і час завжди написані текстом поруч, з київським часом.','Після терміну прибирайте кнопку і пишіть, що робити далі: «Наступний набір у 2028».','Не використовуйте відлік, щоб тиснути («Лишилось 2 місця!»). Лише реальні терміни.','Указуйте часовий пояс у <code>data-deadline</code>: відвідувачі бувають за кордоном.'),
a11y=('<code>role="timer"</code> і <code>aria-live="off"</code>: скринрідер не перебиває відвідувача щохвилини.','Слова «днів / дні / день» узгоджуються з числом.','Немає миготіння і секундного лічильника (WCAG 2.2.2).','Режим «Без анімацій» kspu.edu не зупиняє відлік, але оновлення рідше.'),
errs_=[['Відлік без дати текстом','Дата текстом + відлік'],['Відлік із секундами','Дні, години, хвилини'],['Три відліки на сторінці','Один, решта таблицею'],['Після дедлайну «0 днів 0 годин» і кнопка','«Реєстрацію закрито» без кнопки']],
see_=(('ksu-stepper','Етапи процесу'),('ksu-regform','Форма реєстрації')),fold='countdown')

# ---------------- 7. Відгуки ----------------
def testi(s):
    T=[('Кафедра дала мені не лише знання з програмування, а й перший проєкт для реального замовника ще на третьому курсі.','Марія Іваненко','випускниця 2024, frontend-розробниця'),('Найбільше ціную викладачів, які завжди на зв\'язку, навіть коли ми навчалися онлайн з різних міст.','Олег Савченко','магістр 2025, аналітик даних')]
    return '<div class="ksu-testimonials">'+''.join(f'<figure class="ksu-testimonial"><blockquote><p>{q}</p></blockquote><figcaption><img src="{PORT}" alt="" width="44" height="44"><span><b>{n}</b>{r}</span></figcaption></figure>' for q,n,r in T)+'</div>'
comp('ksu-testimonials','Відгуки','Слова випускників, студентів і партнерів про освітню програму чи подію',
'Відгуки показують програму очима людей, які її пройшли. Абітурієнти довіряють їм більше, ніж опису програми.',
[('Коли','Сторінка освітньої програми, лендинг вступу, сторінка проєкту','new'),('Довжина','До 300 знаків, одна думка','new'),('Підпис','Ім\'я, рік випуску, ким працює зараз','new'),('Клас','<code>.ksu-testimonials</code>, <code>.ksu-testimonial</code>','new')],
lambda s:testi(s),
anatomy=[['Картка','<code>figure.ksu-testimonial</code>','Помаранчева смуга <code>--cta</code> згори'],['Цитата','<code>blockquote</code>','Слова людини без редагування змісту'],['Підпис','<code>figcaption</code>','Фото 44 px, ім\'я, роль']],
when=[['Одна велика цитата ректора','<a href="@@quotes">Цитата</a> (офіційний стиль)'],['2–6 відгуків випускників','Відгуки'],['Відгуки з соцмереж','Перепишіть текстом з дозволу автора, не вставляйте скриншоти']],
rules_=('Тільки справжні відгуки з письмовою згодою автора на публікацію імені і фото (див. <a href="@@pol-privacy">Персональні дані</a>).','До 300 знаків. Довгий відгук скоротіть, погодивши з автором.','Підпис конкретний: рік випуску і поточна робота.','2–6 відгуків. Один виглядає випадковим, десять ніхто не дочитає.','Оновлюйте раз на рік: відгук 2015 року нічого не каже абітурієнту.'),
a11y=('<code>figure</code> + <code>blockquote</code> + <code>figcaption</code>: скринрідер розуміє, хто автор цитати.','Фото декоративне, ім\'я текстом.'),
errs_=[['Вигадані відгуки','Тільки реальні, зі згодою'],['Скриншот коментаря з Instagram','Текст відгуку'],['«Студентка»','«Марія Іваненко, випускниця 2024, frontend-розробниця»']],
see_=(('quotes','Цитати'),('ct-programs','Освітні програми')),fold='testimonials')

# ---------------- 8. Як дістатися ----------------
def campus(s):
    svg=('<svg viewBox="0 0 400 300" role="img" aria-labelledby="cm-'+s+'"><title id="cm-'+s+'">Схема: корпуси 1 і 2 біля головної вулиці, гуртожиток через парк</title>'
         '<rect width="400" height="300" fill="var(--surface-container-low)"/><path d="M0 200 H400" stroke="var(--outline-variant)" stroke-width="22"/><path d="M250 0 V300" stroke="var(--outline-variant)" stroke-width="14"/>'
         '<rect x="290" y="40" width="90" height="120" rx="10" fill="var(--surface-container-high)"/><text x="335" y="105" text-anchor="middle" font-size="12" fill="var(--on-surface-variant)">парк</text>'
         '<rect x="40" y="60" width="140" height="90" rx="8" fill="var(--primary)"/><rect x="60" y="225" width="120" height="55" rx="8" fill="var(--primary)" opacity=".75"/><rect x="300" y="225" width="80" height="55" rx="8" fill="var(--secondary)"/>'
         '<g font-weight="700" font-size="14" fill="var(--on-cta)"><circle cx="110" cy="105" r="14" fill="var(--cta)"/><text x="110" y="110" text-anchor="middle">1</text><circle cx="120" cy="252" r="14" fill="var(--cta)"/><text x="120" y="257" text-anchor="middle">2</text><circle cx="340" cy="252" r="14" fill="var(--cta)"/><text x="340" y="257" text-anchor="middle">3</text></g></svg>')
    L=[('1','Головний корпус','вул. Університетська, 27, Херсон · приймальна комісія, ауд. 101'),('2','Корпус 2','поруч з головним, вхід з подвір\'я · аудиторії 200–320'),('3','Гуртожиток','через парк, 7 хв пішки · вхід за перепусткою')]
    return f'<div class="ksu-campus"><div class="ksu-campus__map">{svg}</div><ol class="ksu-campus__list">'+''.join(f'<li class="ksu-campus__item"><span class="ksu-campus__pin" aria-hidden="true">{n}</span><span><b>{t}</b><small>{d}</small></span></li>' for n,t,d in L)+'</ol></div>'
comp('ksu-campus','Як дістатися','Схема корпусів, адреси і вхід: для абітурієнтів, гостей конференції, нових студентів',
'Блок поєднує просту схему і список місць з тими самими номерами. Список читається і без схеми, тому блок доступний і на телефоні, і для незрячих.',
[('Коли','Сторінка події, контакти підрозділу, лендинг вступу','new'),('Схема','Власний SVG з кольорами теми, не скриншот карти','new'),('Список','Номер → назва → адреса, вхід, аудиторії','new'),('Карта','Посилання «Відкрити в Google Maps» окремо, не вбудований iframe','new')],
lambda s:campus(s),
anatomy=[['Схема','<code>.ksu-campus__map</code>, SVG з <code>role="img"</code> і <code>title</code>','Корпуси, вулиці, мітки з номерами'],['Список','<code>ol.ksu-campus__list</code>','Ті самі номери, що на схемі'],['Мітка','<code>.ksu-campus__pin</code>','Номер у колі <code>--primary</code>']],
when=[['Одна адреса','Просто адреса текстом і посилання на карту'],['Кілька корпусів чи входів','Як дістатися'],['Онлайн-подія','Посилання на трансляцію, без схеми']],
rules_=('Адреса завжди текстом: її копіюють у навігатор.','Номери на схемі і в списку збігаються.','Вказуйте, який саме вхід і поверх, особливо для людей з інвалідністю (пандус, ліфт).','Не вбудовуйте Google Maps iframe на кожну сторінку: він повільний і збирає cookies (див. <a href="@@pol-embeds">Вбудований вміст</a>).','Для кампусу в іншому місті (Івано-Франківськ, онлайн) робіть окремий блок, не змішуйте адреси.'),
a11y=('SVG має <code>role="img"</code> і текстову назву <code>title</code>.','Уся інформація зі схеми є в списку: схема не обовʼязкова для розуміння.','Кольори схеми з токенів, тому вона змінюється в темній темі.'),
errs_=[['Скриншот Google Maps без адреси','Адреса текстом + схема'],['Номери на схемі не збігаються зі списком','Одна нумерація'],['«Вхід з двору» без уточнення','«Вхід з подвір\'я, двері з пандусом»']],
see_=(('contacts-info','Контакти'),('pol-embeds','Вбудований вміст')),fold='directions')

# ---------------- 9. Форма реєстрації ----------------
def regform(s,state=''):
    def fld(i,lab,typ='text',req=True,hint='',extra='',val='',inv='',dis=False):
        cl=' is-invalid' if inv else (' is-valid' if val and not inv else '')
        h=f'<span class="ksu-field__hint" id="{s}-{i}-h">{hint}</span>' if hint else ''
        d=f' aria-describedby="{s}-{i}-h {s}-{i}-e"' if hint else f' aria-describedby="{s}-{i}-e"'
        return f'<div class="ksu-field{cl}"><label for="{s}-{i}">{lab}{" <span class=req aria-hidden=true>*</span>" if req else ""}</label>{h}<input id="{s}-{i}" name="{i}" type="{typ}"{" required" if req else ""}{d}{extra}{f" value=\"{val}\"" if val else ""}{" disabled" if dis else ""}{" aria-invalid=true" if inv else ""}><span class="ksu-field__err" id="{s}-{i}-e" role="alert">{inv}</span></div>'
    inv=state=='err'
    o=f'<form class="ksu-regform" action="#" aria-labelledby="{s}-t"><p id="{s}-t" style="margin:0;font-weight:700">Реєстрація учасника</p>'
    o+=f'<div class="ksu-regform__summary" tabindex="-1" role="alert" hidden></div>'
    o+='<div class="ksu-regform__row">'+fld('name','Ім\'я та прізвище',extra=' autocomplete="name"',val='' if not inv else '',inv='Заповніть це поле' if inv else '')+fld('email','Електронна пошта','email',hint='На неї прийде підтвердження',extra=' autocomplete="email"',val='olena@gmail' if inv else '',inv='Вкажіть пошту у форматі name@example.com' if inv else '')+'</div>'
    o+=f'<div class="ksu-field"><label for="{s}-org">Установа</label><input id="{s}-org" name="org" autocomplete="organization"></div>'
    o+=f'<fieldset class="ksu-field"><legend>Формат участі <span class="req" aria-hidden="true">*</span></legend><label class="ksu-field--check" style="display:flex"><input type="radio" name="fmt-{s}" value="off" checked> Очно</label><label class="ksu-field--check" style="display:flex"><input type="radio" name="fmt-{s}" value="on"> Онлайн</label></fieldset>'
    o+=f'<div class="ksu-field ksu-field--check"><input type="checkbox" id="{s}-ok" required aria-describedby="{s}-ok-e" data-req="Потрібна згода, щоб ми могли надіслати підтвердження"><label for="{s}-ok">Погоджуюсь на обробку персональних даних для участі в події</label></div><span class="ksu-field__err" id="{s}-ok-e"></span>'
    o+=f'<div><button class="btn-cta" type="submit">Зареєструватися</button></div><div class="ksu-regform__ok" tabindex="-1" hidden><b>Дякуємо!</b> Підтвердження надіслано на вашу пошту.</div></form>'
    return o
comp('ksu-regform','Форма реєстрації','Реєстрація на подію з перевіркою полів і зрозумілими помилками',
'Форма для події, гуртка чи консультації. Помилки показуються після спроби надіслати або після виходу з поля, з поясненням, як виправити, а згори з\'являється перелік з посиланнями на поля.',
[('Коли','Реєстрація, де потрібні 3–6 полів; для довгих анкет офіційна <a href="@@google-form">Google Форма</a> або <a href="@@forms">форма kspu.edu</a>','new'),('Поля','Мінімум: ім\'я, пошта, згода','new'),('Помилки','Під полем червоним + перелік згори з посиланнями','new'),('Клас','<code>form.ksu-regform</code>, <code>.ksu-field</code>','new')],
lambda s:regform(s),
st=states(('Порожня',regform('e1')),('З помилками',regform('e2','err'))),
anatomy=[['Поле','<code>.ksu-field</code>','Підпис над полем, підказка, повідомлення про помилку'],['Обовʼязкове','<code>*</code> + атрибут <code>required</code>','Зірочка схована від скринрідера, він чує «обовʼязкове»'],['Підказка','<code>.ksu-field__hint</code>','Формат або навіщо поле, звʼязано <code>aria-describedby</code>'],['Помилка','<code>.ksu-field__err</code>, стан <code>.is-invalid</code>','Що не так і як виправити'],['Перелік помилок','<code>.ksu-regform__summary</code>','Посилання на кожне поле з помилкою'],['Успіх','<code>.ksu-regform__ok</code>','Підтвердження і що далі']],
when=[['Реєстрація на конференцію','Форма реєстрації або Google Форма'],['Збір звернень','Офіційна <a href="@@mod-wish">форма зворотного звʼязку</a> kspu.edu'],['Опитування на 20 питань','Google Форма']],
rules_=('Питайте лише те, що справді потрібно. Кожне зайве поле зменшує кількість заявок.','Підпис завжди над полем, не замість нього (не використовуйте лише placeholder).','Повідомлення про помилку каже, як виправити: «Вкажіть пошту у форматі name@example.com», а не «Невірне значення».','Не перевіряйте поле, поки людина його заповнює. Перевіряйте при виході з поля і при надсиланні.','Кнопка називає дію: «Зареєструватися», не «Надіслати» і не «ОК».','Згода на обробку персональних даних окремим прапорцем, не заповненим наперед.','Після надсилання кажіть, що буде далі: лист, дзвінок, дата.'),
a11y=('Кожне поле має <code>label for</code>; групи радіокнопок у <code>fieldset</code> з <code>legend</code>.','Помилки звʼязані з полем через <code>aria-describedby</code>, поле отримує <code>aria-invalid="true"</code>.','Після невдалого надсилання фокус переходить на перелік помилок, після успіху на повідомлення про успіх.','<code>autocomplete</code> для імені, пошти, установи (WCAG 1.3.5).','Помилку видно не тільки кольором: є текст і рамка.'),
errs_=[['Підпис лише в placeholder','Підпис над полем'],['«Помилка у формі!» без уточнення','Перелік полів з посиланнями'],['Прапорець згоди вже відмічений','Порожній прапорець'],['Кнопка «Submit»','«Зареєструватися»'],['15 полів для реєстрації на вебінар','Ім\'я, пошта, згода']],
see_=(('forms','Форми'),('google-form','Google Форма'),('pol-privacy','Персональні дані')),fold='registration-form')

# ---------------- 10. Порожні стани ----------------
def empty(s,k=''):
    if k=='error':return f'<div class="ksu-empty ksu-empty--error" role="alert"><span class="ksu-empty__ico">{ICO["warn"]}</span><p class="ksu-empty__title">Не вдалося завантажити новини</p><p class="ksu-empty__text">Перевірте інтернет і спробуйте ще раз. Якщо помилка повторюється, напишіть на webmaster@ksu.ks.ua.</p><div class="ksu-empty__actions"><button class="btn-cta" type="button">Спробувати ще раз</button></div></div>'
    if k=='loading':return '<div class="ksu-empty ksu-empty--loading" aria-busy="true"><p class="sr-only">Завантаження новин…</p><div class="ksu-skeleton" style="width:100%;max-width:28rem" aria-hidden="true"><i></i><i></i><i></i></div></div>'
    if k=='first':return f'<div class="ksu-empty"><span class="ksu-empty__ico">{ICO["doc"]}</span><p class="ksu-empty__title">Документів поки немає</p><p class="ksu-empty__text">Тут з\'являться положення і накази кафедри. Перший документ додає відповідальний за сайт.</p><div class="ksu-empty__actions"><a class="btn-outline-light" href="@@ct-registry">Реєстр документів ХДУ</a></div></div>'
    return f'<div class="ksu-empty"><span class="ksu-empty__ico">{ICO["search"]}</span><p class="ksu-empty__title">За фільтром «Наука» нічого немає</p><p class="ksu-empty__text">Спробуйте іншу тему або перегляньте всі новини факультету.</p><div class="ksu-empty__actions"><button class="btn-cta" type="button">Скинути фільтр</button><a class="btn-outline-light" href="@@news-archive">Архів новин</a></div></div>'
comp('ksu-empty','Порожні стани і помилки','Що показати, коли список порожній, ще вантажиться або не завантажився',
'Порожній блок без пояснення виглядає як зламаний сайт. Порожній стан каже, чому тут нічого немає і що зробити далі.',
[('Чотири стани','Нічого не знайдено · ще немає вмісту · завантаження · помилка','new'),('Формула','Іконка → що сталося → чому → кнопка дії','new'),('Тон','Спокійний, без «Упс!» і вини відвідувача','new'),('Клас','<code>.ksu-empty</code>, <code>--error</code>, <code>--loading</code>, <code>.ksu-skeleton</code>','new')],
lambda s:empty(s),
st=states(('Нічого не знайдено',empty('a')),('Ще немає вмісту',empty('b','first')),('Завантаження',empty('c','loading')),('Помилка',empty('d','error'))),
anatomy=[['Іконка','<code>.ksu-empty__ico</code>','Пошук, документ, попередження'],['Заголовок','<code>.ksu-empty__title</code>','Що сталося, одним реченням'],['Текст','<code>.ksu-empty__text</code>','Чому і що можна зробити'],['Дії','<code>.ksu-empty__actions</code>','1–2 кнопки'],['Скелет','<code>.ksu-skeleton</code>','Сірі смуги замість тексту під час завантаження']],
when=[['Фільтр без результатів','«Нічого не знайдено» + «Скинути фільтр»'],['Новий розділ без новин','«Ще немає» + куди подивитися зараз'],['Модуль не відповідає','«Помилка» + «Спробувати ще раз»'],['Сторінка не існує','<a href="@@not-found">Сторінка 404</a>']],
rules_=('Ніколи не лишайте порожній білий блок.','Пишіть людською мовою: «Не вдалося завантажити новини», не «Error 500».','Завжди давайте дію: скинути, повторити, перейти в архів.','Не звинувачуйте відвідувача: «Ви ввели неправильно» → «Спробуйте іншу тему».','Розділ без вмісту краще не публікувати взагалі (див. <a href="@@content-health">Здоров\'я вмісту</a>); порожній стан тільки тимчасово.'),
a11y=('Помилка має <code>role="alert"</code>, скринрідер повідомить про неї одразу.','Під час завантаження блок має <code>aria-busy="true"</code> і прихований текст «Завантаження…».','Скелет не анімується, якщо увімкнено «Без анімацій» або системне зменшення руху.'),
errs_=[['Порожній блок без тексту','Порожній стан з поясненням'],['«Упс! Щось пішло не так 😢»','«Не вдалося завантажити новини. Спробуйте ще раз.»'],['Вічний спінер','Після 10 с показуйте помилку з кнопкою']],
see_=(('ksu-chips','Фільтри-чипи'),('not-found','Сторінка 404'),('ux-texts','Тексти інтерфейсу')),fold='empty-states')

# ---------------- 11. Етапи процесу ----------------
def stepper(s,cur=1):
    S=[('Реєстрація кабінету','до 1 липня'),('Подання заяви','1–31 липня'),('Вступні іспити','1–15 серпня'),('Рейтинг і зарахування','до 25 серпня')]
    o='<ol class="ksu-stepper">'
    for i,(t,d) in enumerate(S):
        k=' ksu-stepper__item--done' if i<cur else ' ksu-stepper__item--current' if i==cur else ''
        ac=' aria-current="step"' if i==cur else ''
        o+=f'<li class="ksu-stepper__item{k}"{ac}><b>{t}</b><small>{d}</small>'+('<span class="sr-only"> (виконано)</span>' if i<cur else '')+'</li>'
    return o+'</ol>'
comp('ksu-stepper','Етапи процесу','Послідовні кроки: вступ, оформлення документів, подання на конкурс',
'Етапи показують весь шлях і де відвідувач зараз. Це не навігація: кроки не клікабельні, вони пояснюють порядок і терміни.',
[('Коли','3–6 послідовних кроків з термінами','new'),('Стани','Виконано (галочка) · поточний (смуга <code>--cta</code>) · майбутній','new'),('Розташування','У рядок на широкому екрані, у стовпчик на телефоні','new'),('Клас','<code>ol.ksu-stepper</code>, <code>aria-current="step"</code>','new')],
lambda s:stepper(s),
st=states(('Початок',stepper('a',0)),('Середина',stepper('b',2)),('Усе виконано',stepper('c',4))),
anatomy=[['Список','<code>ol.ksu-stepper</code>','Нумерація автоматична'],['Крок','<code>.ksu-stepper__item</code>','Назва і термін'],['Виконано','<code>--done</code> + прихований текст «(виконано)»','Галочка в колі'],['Поточний','<code>--current</code>, <code>aria-current="step"</code>','Обвідка і смуга']],
when=[['Вступна кампанія','Етапи + відлік до найближчого терміну'],['Як отримати довідку','Етапи або простий нумерований список'],['Порядок дій у редакторі','Звичайний нумерований список']],
rules_=('Від 3 до 6 кроків.','Назва кроку починається з іменника: «Подання заяви», не «Подайте заяву».','Термін у кожному кроці, якщо він є.','Поточний крок оновлюйте вручну або за датою; не лишайте застарілий стан після кампанії.','Деталі кожного кроку давайте нижче текстом або посиланням.'),
a11y=('Нумерований список <code>ol</code>.','Поточний крок має <code>aria-current="step"</code>, виконані прихований текст «(виконано)».','Стан видно не тільки кольором: галочка і обвідка.'),
errs_=[['Етапи-кнопки, що нікуди не ведуть','Неклікабельні етапи + посилання нижче'],['9 кроків','До 6, решту обʼєднати'],['Поточний крок з минулого року','Оновлювати або прибрати після кампанії']],
see_=(('ksu-countdown','Відлік і дедлайн'),('ct-programs','Освітні програми')),fold='steps')

# ---------------- 12. Історія ----------------
def history(s,wide=False):
    H=[('1917','Заснування Херсонського учительського інституту',True),('1962','Реорганізація в педагогічний інститут',False),('2002','Статус Херсонського державного університету',True),('2022','Робота онлайн і кампус в Івано-Франківську',False)]
    return f'<ol class="ksu-history{" ksu-history--wide" if wide else ""}">'+''.join(f'<li class="ksu-history__item{" ksu-history__item--key" if k else ""}"><span class="ksu-history__year">{y}</span><p>{t}</p></li>' for y,t,k in H)+'</ol>'
comp('ksu-history','Історія (таймлайн)','Ключові дати підрозділу чи проєкту на одній лінії',
'Таймлайн для сторінок «Про нас» і «Історія»: 4–10 ключових дат замість довгого тексту. На широкому екрані лінія горизонтальна, на вузькому вертикальна. Для біографії керівника є офіційний <code>.pf-timeline</code>.',
[('Коли','Історія факультету, кафедри, проєкту','new'),('Дат','4–10 ключових','new'),('Виділення','Найважливіші дати точкою <code>--cta</code>','new'),('Клас','<code>.ksu-history</code>, <code>--wide</code> для горизонтальної лінії від 900 px','new')],
lambda s:history(s,True),
st=states(('Вертикальна (вузький блок)',history('v'))),
anatomy=[['Лінія','<code>ol.ksu-history</code>','Вертикальна; з <code>--wide</code> горизонтальна на широкому блоці'],['Подія','<code>.ksu-history__item</code>','Рік і одне речення'],['Ключова подія','<code>--key</code>','Точка кольору <code>--cta</code>']],
when=[['Біографія керівника','Офіційний <code>.pf-timeline</code> (див. <a href="@@ct-leader">Сторінка керівника</a>)'],['Історія кафедри','Таймлайн + текст нижче'],['Новини проєкту','Стрічка новин, не таймлайн']],
rules_=('Одне речення на подію, до 120 знаків.','Дати в хронологічному порядку від давніх до нових.','Не більше 10 подій; повну історію давайте текстом нижче.','Перевіряйте дати за офіційною сторінкою «Історія» університету.'),
a11y=('Нумерований список: порядок важливий.','Ключова подія виділена кольором точки; для скринрідера важливість має бути зрозуміла з тексту.'),
errs_=[['30 дат','До 10 ключових'],['Абзац тексту в кожній точці','Одне речення'],['Дати не по порядку','Хронологічно']],
see_=(('ct-leader','Сторінка керівника'),('tpl-about','Шаблон «Про підрозділ»')),fold='history')
