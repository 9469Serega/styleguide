"""Розширення 2026-12, пункт 5: бренд ХДУ поза сайтом (соцмережі, пошта, презентації, сертифікати, афіші, відео)."""
from c_lib import *
from c9 import facts
SL={'brand-out':'beyond-web','bo-social':'social-posts','bo-stories':'stories','bo-covers':'social-covers','bo-email':'newsletter','bo-signature':'email-signature','bo-slides':'presentations','bo-certificates':'certificates','bo-posters':'posters','bo-video':'video'}
ITEMS=('brand-out',['bo-social','bo-stories','bo-covers','bo-email','bo-signature','bo-slides','bo-certificates','bo-posters','bo-video'])
EMB='@@img/logo-main-color.webp'
GRAD='linear-gradient(135deg,var(--brand-navy),var(--primary) 60%,var(--brand-academic))'

def art(w,h,inner,width=300,bg=GRAD,color='#fff',pad='7%'):
    return f'<div style="width:{width}px;max-width:100%;aspect-ratio:{w}/{h};background:{bg};color:{color};border-radius:10px;position:relative;overflow:hidden;box-shadow:var(--elevation-1);padding:{pad};display:flex;flex-direction:column;font-family:var(--font);container-type:inline-size">{inner}</div>'
def em(size='14cqw',pos='',under=True):
    u='background:#fff;border-radius:50%;padding:1.2cqw;' if under else ''
    return f'<img src="{EMB}" alt="" style="width:{size};{u}{pos}">'
def frame(*items):return '<div style="display:flex;flex-wrap:wrap;gap:20px;align-items:flex-end">'+''.join(f'<figure style="margin:0;display:flex;flex-direction:column;gap:6px">{a}<figcaption style="font-size:.78rem;color:var(--on-surface-variant)">{c}</figcaption></figure>' for a,c in items)+'</div>'
def safe(w,h,inner,width=300,zone=('10%','14%')):
    return art(w,h,inner+f'<div aria-hidden="true" style="position:absolute;inset:{zone[0]} 6% {zone[1]};border:2px dashed rgba(245,158,11,.9);border-radius:6px;pointer-events:none"></div>',width)

page('brand-out','Бренд поза сайтом','Соцмережі, розсилки, підпис листа, презентації, сертифікати, афіші і відео в стилі ХДУ',
B_BB+' '+B_NEW+lead('Університет бачать не тільки на kspu.edu: у стрічці Instagram, у листі від кафедри, на слайді доповіді, на сертифікаті учасника. Брендбук ХДУ задає логотип і кольори; ці сторінки пояснюють, як скласти з них кожен такий матеріал.')+
facts([('Основа','Брендбук ХДУ: емблема, кольори, поле навколо логотипа','bb'),('Що додано','Розміри, сітки, шаблони і правила для 9 типів матеріалів','new'),('Генератор','Обкладинки для соцмереж: <a href="@@tool-cover">Генератор обкладинок</a>','new')])+
'<div class="gcards">'+''.join(f'<div class="gcard"><h3><a href="@@{s}">{t}</a></h3><p>{d}</p></div>' for s,t,d in [('bo-social','Дописи в соцмережах','Instagram, Facebook, Telegram, LinkedIn'),('bo-stories','Сторіз і вертикальні відео','1080×1920, безпечні зони'),('bo-covers','Обкладинки сторінок','Facebook, YouTube, LinkedIn, Telegram'),('bo-email','Email-розсилка','Лист-дайджест на 600 px'),('bo-signature','Підпис листа','Генератор HTML-підпису'),('bo-slides','Презентації','Титул, зміст, фінал, графіки'),('bo-certificates','Сертифікати і грамоти','А4 альбомна, поля, підписи'),('bo-posters','Афіші і банери подій','А3, банер 1200×630'),('bo-video','Відео','Заставка, титри, фінальний кадр')])+'</div>'+
h2('Спільні правила '+B_BB+' '+B_NEW)+rules('Емблема ХДУ на кожному матеріалі, у полі не менше ¼ її діаметра від країв і тексту.','На темному або фото-фоні емблема на білій круглій підкладці.','Кольори: сині брендбука і токени сайту; помаранчевий <code>--cta</code> лише для головного акценту.','Шрифт Montserrat (у Canva і PowerPoint є в списку), запасний Segoe UI або Arial.','Текст на картинці коротко: до 7 слів у заголовку. Подробиці в підписі допису.','Повна назва «Херсонський державний університет» або «ХДУ», не KSPU.'))

# ---------- Дописи ----------
p1=art(1080,1350,em('16cqw')+'<div style="margin-top:auto"><div style="font-size:4.2cqw;font-weight:700;color:var(--cta);letter-spacing:.06em;text-transform:uppercase">Новини ХДУ</div><div style="font-size:9cqw;font-weight:800;line-height:1.1;margin-top:2cqw">Друге місце на хакатоні EdTech 2027</div><div style="font-size:4.4cqw;margin-top:3cqw;color:var(--brand-ice)">Факультет цифрових технологій</div></div>')
p2=art(1080,1080,'<div style="display:flex;justify-content:space-between;align-items:center">'+em('13cqw')+'<span style="font-size:4cqw;font-weight:700;background:var(--cta);color:var(--on-cta);padding:1.4cqw 3cqw;border-radius:99px">15 травня</span></div><div style="margin-top:auto;font-size:8.5cqw;font-weight:800;line-height:1.1">Конференція «Цифрові технології в освіті»</div><div style="font-size:4.2cqw;margin-top:2.5cqw;color:var(--brand-ice)">Реєстрація до 1 травня</div>')
p3=art(1200,630,'<div style="display:flex;gap:4cqw;align-items:center;height:100%">'+em('20cqw')+'<div><div style="font-size:6.2cqw;font-weight:800;line-height:1.1">Вступ 2027: прийом заяв відкрито</div><div style="font-size:3.2cqw;margin-top:2cqw;color:var(--brand-ice)">kspu.edu/vstup</div></div></div>',360)
page('bo-social','Дописи в соцмережах','Розміри, сітка і три типи дописів: новина, подія, посилання',
B_BB+' '+B_NEW+lead('Допис у стрічці бачать пів секунди. Тому картинка в стилі ХДУ впізнається з першого погляду: синій фон брендбука, емблема в кутку, один короткий заголовок.')+
facts([('Instagram','1080×1350 (4:5) або 1080×1080','new'),('Facebook, LinkedIn','1200×630 для посилань, 1080×1080 для фото','new'),('Telegram','1280×720 або 1080×1080','new'),('Заголовок','До 7 слів, не менше 6 % ширини картинки','new')])+
h2('Три типи '+B_NEW)+demo('Шаблони',frame((p1,'Новина · Instagram 1080×1350'),(p2,'Подія · 1080×1080'),(p3,'Посилання · 1200×630')))+
h2('Сітка '+B_NEW)+table(['Елемент','Де','Розмір'],[['Емблема на підкладці','Лівий верхній кут, поле 7 %','14–16 % ширини'],['Мітка (Новини, Подія, дата)','Над заголовком або праворуч від емблеми','4 % ширини, ВЕРХНІЙ РЕГІСТР'],['Заголовок','Нижня третина','8–9 % ширини, до 3 рядків'],['Підзаголовок','Під заголовком','4–4,5 % ширини, колір #C7E0F4']])+
h2('З фото '+B_NEW)+rules('Фото на весь кадр, знизу затемнення від <code>--brand-navy</code> до прозорого на 50 % висоти.','Заголовок на затемненні, не на обличчях.','Без тексту на самому фото (див. <a href="@@fd-photo">Стиль фотографій</a>).')+
h2('Правила '+B_NEW)+rules('Одна думка на картинку. Деталі в тексті допису.','Текст допису дублює головне з картинки: картинку не прочитає скринрідер.','Alt-текст у налаштуваннях Instagram і Facebook (див. <a href="@@alt">Альтернативний текст</a>).','Хештеги в кінці, 1–3: #ХДУ #KSU і тематичний.','Посилання в Telegram і Facebook повне, в Instagram «посилання в профілі».')+
dd(['Синій фон брендбука або фото з затемненням','Емблема на білій підкладці','До 7 слів'],['Різнокольорові шаблони Canva','Емблема без підкладки на фото','Абзац тексту на картинці'])+
see(('tool-cover','Генератор обкладинок'),('pol-social','Соцмережі: правила'),('og-share','Картка посилання')))

# ---------- Сторіз ----------
st=safe(1080,1920,em('16cqw')+'<div style="margin-top:auto;margin-bottom:22%"><div style="font-size:4.4cqw;font-weight:700;color:var(--cta);text-transform:uppercase;letter-spacing:.06em">День відкритих дверей</div><div style="font-size:10cqw;font-weight:800;line-height:1.08;margin-top:2cqw">Приходь знайомитися з ХДУ</div><div style="margin-top:4cqw;display:inline-block;background:var(--cta);color:var(--on-cta);font-weight:700;font-size:4.6cqw;padding:2cqw 4.5cqw;border-radius:99px">20 квітня, 11:00</div></div>',220)
page('bo-stories','Сторіз і вертикальні відео','1080×1920: безпечні зони, де текст не перекриють кнопки',
B_NEW+lead('У сторіз Instagram і Facebook та у вертикальних відео верх і низ кадру перекривають аватар, кнопки і поле відповіді. Важливе тримайте в безпечній зоні.')+
facts([('Розмір','1080×1920 (9:16)','new'),('Безпечна зона','Без 250 px зверху і 340 px знизу (пунктир на прикладі)','new'),('Тривалість','Сторіз до 15 с на кадр; відео до 60 с','new')])+
demo('Сторіз з безпечною зоною',frame((st,'Пунктир: безпечна зона')))+
rules('Емблема і заголовок усередині безпечної зони.','Субтитри до всіх відео з голосом: більшість дивиться без звуку.','Наліпка-посилання замість тексту «посилання в профілі».','Не більше 5 кадрів в одній історії.')+
see(('bo-video','Відео'),('bo-social','Дописи')))

# ---------- Обкладинки ----------
def cov(w,h,width,txt,emw='9cqw'):
    return safe(w,h,f'<div style="display:flex;align-items:center;gap:3cqw;height:100%">{em(emw)}<div style="font-size:3.6cqw;font-weight:800;line-height:1.15">{txt}</div></div>',width,('18%','18%'))
page('bo-covers','Обкладинки сторінок','Facebook, YouTube, LinkedIn, Telegram: розміри і де кадр обрізається',
B_NEW+lead('Обкладинку показують по-різному на ПК і телефоні: краї обрізаються. Тому весь текст і емблема мають бути в середній безпечній смузі.')+
facts([('Офіційні акаунти','Перелік і правила на <a href="@@pol-social">Соцмережі: правила</a>','sg'),('Підрозділи','Обкладинка за цим шаблоном, аватар емблема ХДУ або лок-ап підрозділу','new')])+
table(['Платформа','Розмір файлу','Безпечна зона'],[['Facebook (сторінка)','1640×624','Центр ~1340×360'],['YouTube (канал)','2560×1440','Центр 1546×423'],['LinkedIn (сторінка)','1128×191','Ліва третина перекрита логотипом на телефоні'],['Telegram (канал)','Аватар 640×640','Коло, поле 10 %']])+
note('Розміри платформи змінюють. Значення актуальні на грудень 2026; перед публікацією звірте з довідкою платформи.')+
demo('Шаблони',frame((cov(1640,624,420,'Факультет цифрових технологій ХДУ'),'Facebook 1640×624'),(cov(2560,1440,420,'Кафедра комп\'ютерних наук · відео лекцій і подій','6cqw'),'YouTube 2560×1440')))+
rules('Аватар: емблема ХДУ або лок-ап підрозділу (див. <a href="@@pl-avatar">Аватар у соцмережах</a>).','Обкладинка без дрібного тексту: назва підрозділу і, за бажанням, гасло.','Не ставте на обкладинку дати подій: її рідко оновлюють.')+
see(('pl-avatar','Аватар'),('tool-cover','Генератор обкладинок')))

# ---------- Розсилка ----------
mail=('<div style="max-width:600px;margin:0 auto;background:#fff;border:1px solid var(--outline-variant);font-family:var(--font);color:#1E293B">'
 '<div style="background:#16315C;color:#fff;padding:18px 24px;display:flex;align-items:center;gap:12px"><img src="'+EMB+'" alt="ХДУ" width="44" height="44" style="background:#fff;border-radius:50%;padding:2px"><div><b style="font-size:15px">Новини кафедри комп\'ютерних наук</b><div style="font-size:12px;color:#C7E0F4">Дайджест · березень 2027</div></div></div>'
 '<div style="padding:24px"><h2 style="margin:0 0 8px;font-size:20px;color:#1E3A8A">Друге місце на хакатоні EdTech 2027</h2><p style="margin:0 0 12px;font-size:15px;line-height:1.55">Команда третього курсу розробила застосунок для підготовки до НМТ і посіла друге місце серед 48 команд.</p><a href="#" style="display:inline-block;background:#F59E0B;color:#1E293B;font-weight:700;text-decoration:none;padding:10px 20px;border-radius:999px;font-size:14px">Читати новину</a>'
 '<hr style="border:0;border-top:1px solid #CBD5E1;margin:22px 0"><h3 style="margin:0 0 6px;font-size:16px">Ще в цьому місяці</h3><ul style="margin:0;padding-left:18px;font-size:14px;line-height:1.7"><li><a href="#" style="color:#1E3A8A">Гостьова лекція: як потрапити на стажування</a></li><li><a href="#" style="color:#1E3A8A">Консультації на весняний семестр</a></li></ul></div>'
 '<div style="background:#F1F5F9;padding:16px 24px;font-size:12px;color:#475569;line-height:1.6">Херсонський державний університет · кафедра комп\'ютерних наук<br>Ви отримали цей лист, бо підписалися на новини кафедри. <a href="#" style="color:#475569">Відписатися</a></div></div>')
page('bo-email','Email-розсилка','Лист-дайджест на 600 px: шапка, головна новина, список, футер з відпискою',
B_SG+' '+B_NEW+lead('Розсилку новин ХДУ веде офіційна підписка kspu.edu (див. <a href="@@news-subscribe">Підписка на новини</a>). Якщо підрозділ робить власний дайджест (наприклад, у Mailchimp або Google Groups), він має виглядати як частина університету.')+
facts([('Ширина','600 px','new'),('Верстка','Таблиці і стилі в рядку: поштові програми не читають CSS-файли','new'),('Кольори','Ті самі HEX, що токени; змінні CSS у листах не працюють','new'),('Відписка','Обовʼязково у футері','sg')])+
demo('Лист-дайджест',mail)+
rules('Тема листа конкретна: «Дайджест кафедри: хакатон, лекція, консультації», не «Новини».','Одна головна новина з кнопкою, решта списком посилань.','Картинки з alt і не важливіші за текст: багато поштових програм їх не показують.','Посилання ведуть на kspu.edu, не на копії текстів.','Відписка в один клік; адреси тільки тих, хто підписався сам (див. <a href="@@pol-privacy">Персональні дані</a>).','Розсилка не частіше раз на тиждень.')+
see(('news-subscribe','Підписка на новини'),('bo-signature','Підпис листа')))

# ---------- Підпис ----------
page('bo-signature','Підпис листа','Однаковий підпис для службової пошти: що в ньому і генератор',
B_NEW+lead('Службовий лист з підписом за єдиним зразком одразу показує, що пише університет. Заповніть форму, скопіюйте підпис і вставте в налаштування пошти.')+
facts([('Рядків','До 5: ім\'я, посада, підрозділ, контакти, сайт','new'),('Логотип','Емблема 48 px з посиланням на kspu.edu','new'),('Без','Цитат, банерів, кольорових фонів, вкладених картинок замість тексту','new')])+
'<div class="demo"><div class="demo__bar"><b>Генератор підпису</b></div><div class="demo__view"><div class="tool-sig" data-tool="signature"><div class="lkb"><div class="lkb__f">'
 '<label>Ім\'я та прізвище<input data-f="name" value="Олена Коваль"></label><label>Посада<input data-f="role" value="доцентка кафедри комп\'ютерних наук"></label><label>Підрозділ<input data-f="unit" value="Факультет цифрових технологій"></label><label>Пошта<input data-f="mail" value="o.koval@ksu.ks.ua"></label><label>Телефон (необовʼязково)<input data-f="tel" value=""></label>'
 '</div><div class="lkb__p"><div class="tool-sig__out" style="background:#fff;padding:16px;border:1px solid var(--outline-variant);border-radius:8px"></div><p style="display:flex;gap:8px;flex-wrap:wrap;margin:.75rem 0 0"><button type="button" class="btn-cta" data-act="copy-rich">Скопіювати підпис</button><button type="button" class="btn-outline-light" data-act="copy-html">Скопіювати HTML</button></p><p class="tool-sig__msg" aria-live="polite" style="font-size:.85rem;color:var(--on-surface-variant)"></p></div></div></div></div></div>'
 '<script src="@@tools/ksu-tools.js" defer></script>'+
h2('Як вставити '+B_NEW)+table(['Пошта','Де'],[['Gmail (ksu.ks.ua на Google Workspace)','Налаштування → Усі налаштування → Загальні → Підпис → вставити Ctrl+V'],['Outlook','Параметри → Пошта → Підпис'],['Телефон','Налаштування застосунку пошти → Підпис; там лише текстовий варіант']])+
rules('Ім\'я і посада повністю, без скорочень.','Тільки службова пошта @ksu.ks.ua.','Без особистого мобільного, якщо він не службовий.','Не вставляйте підпис картинкою: його не скопіюють і не прочитає скринрідер.')+
see(('bo-email','Email-розсилка'),('spelling','Правопис посад')))

# ---------- Презентації ----------
def sl(inner,bg=GRAD,color='#fff'):return art(16,9,inner,260,bg,color,'5%')
s1=sl(em('12cqw')+'<div style="margin-top:auto"><div style="font-size:7cqw;font-weight:800;line-height:1.1">Цифрові технології в освіті</div><div style="font-size:3.4cqw;color:var(--brand-ice);margin-top:1.5cqw">Олена Коваль · ХДУ · 15 травня 2027</div></div>')
s2=sl('<div style="font-size:5.2cqw;font-weight:800;color:#1E3A8A">Три висновки</div><ol style="font-size:3.6cqw;line-height:1.5;margin:3cqw 0 0;padding-left:5cqw"><li>Онлайн-курси працюють, якщо є живий зв\'язок</li><li>Доступність вигідна всім</li><li>Дані допомагають вчасно помітити відставання</li></ol><div style="margin-top:auto;display:flex;justify-content:space-between;font-size:2.6cqw;color:#475569"><span>ХДУ · Цифрові технології в освіті</span><span>3</span></div>','#fff','#1E293B')
s3=sl('<div style="display:flex;flex-direction:column;align-items:center;justify-content:center;height:100%;text-align:center;gap:2cqw">'+em('14cqw')+'<div style="font-size:6.5cqw;font-weight:800">Дякую!</div><div style="font-size:3.2cqw;color:var(--brand-ice)">o.koval@ksu.ks.ua · kspu.edu</div></div>')
page('bo-slides','Презентації','Титульний, змістовий і фінальний слайди; графіки і таблиці в кольорах ХДУ',
B_BB+' '+B_NEW+lead('Офіційний шаблон презентації є в розділі «Фірмовий стиль університету» на kspu.edu (див. <a href="@@pl-slides">Логотип на слайді</a>). Тут правила наповнення: як не зіпсувати шаблон текстом і графіками.')+
facts([('Формат','16:9','bb'),('Шрифт','Montserrat; запасний Segoe UI','new'),('Текст','До 6 рядків і 40 слів на слайд','new'),('Розмір тексту','Не менше 24 pt; підписи 18 pt','new')])+
demo('Три типи слайдів',frame((s1,'Титул'),(s2,'Зміст'),(s3,'Фінал')))+
h2('Графіки і таблиці '+B_NEW)+table(['Що','Як'],[['Порядок кольорів у графіку','#1E3A8A → #0266B1 → #66B6E7 → #F59E0B → #8E8F91'],['Головна величина','Помаранчевий #F59E0B, решта сині'],['Підписи','Прямо на графіку, без легенди, якщо серій до 3'],['Таблиця','До 5 рядків і 4 стовпців; більше в роздатку']])+
rules('Логотип лише на титулі й фіналі, на внутрішніх слайдах не дублюйте.','Один слайд, одна думка; заголовок слайда це висновок, а не тема: «Онлайн-курси працюють» замість «Результати».','Фото на весь слайд без рамок і тіней.','Без анімацій переходів, крім простого «Поява».','Перед показом експортуйте PDF: шрифти не «злетять» на чужому комп\'ютері.')+
see(('pl-slides','Логотип на слайді'),('fd-photo','Стиль фотографій')))

# ---------- Сертифікати ----------
cert=art(297,210,'<div style="position:absolute;inset:3%;border:2px solid #005395;border-radius:4px"></div><div style="display:flex;align-items:center;gap:2cqw;position:relative">'+em('9cqw',under=False)+'<div style="font-size:2.4cqw;font-weight:700;color:#16315C;text-transform:uppercase;letter-spacing:.04em">Херсонський державний університет</div></div><div style="text-align:center;margin:auto 0;position:relative"><div style="font-size:6cqw;font-weight:800;color:#1E3A8A;letter-spacing:.06em">СЕРТИФІКАТ</div><div style="font-size:2.6cqw;color:#475569;margin-top:1cqw">засвідчує, що</div><div style="font-size:4.6cqw;font-weight:700;margin:1.5cqw 0;color:#1E293B">Марія Іваненко</div><div style="font-size:2.4cqw;color:#475569;max-width:70%;margin:0 auto">взяла участь у науково-практичній конференції «Цифрові технології в освіті 2027» з доповіддю (6 годин, 0,2 кредиту ЄКТС)</div></div><div style="display:flex;justify-content:space-between;font-size:2cqw;color:#475569;position:relative"><span>15–16 травня 2027<br>Реєстр. № 2027-145</span><span style="text-align:right">________________<br>Голова оргкомітету</span></div>',440,'#fff','#1E293B','5%')
page('bo-certificates','Сертифікати і грамоти','А4 альбомна: поля, порядок тексту, підписи і реєстраційний номер',
B_BB+' '+B_NEW+lead('Сертифікат учасника, грамота, подяка: їх зберігають роками і показують роботодавцям, тому на них особливо помітна недбалість.')+
facts([('Формат','А4 альбомна, 297×210 мм','new'),('Поля','15 мм, рамка 1 pt #005395 (опційно)','bb'),('Шрифт','Montserrat; Romul лише для дипломів','bb'),('Обовʼязково','Дата, реєстраційний номер, підпис, обсяг годин для підвищення кваліфікації','new')])+
demo('Сертифікат учасника',cert)+
rules('Порядок: університет → тип документа → кому → за що → дата, номер, підпис.','Ім\'я в називному відмінку, без скорочень.','Для підвищення кваліфікації вкажіть години і кредити ЄКТС.','Реєстраційний номер з реєстру, щоб сертифікат можна було перевірити.','Без кліпартів, лаврових вінків і золотих градієнтів.','Електронний сертифікат у PDF з текстовим шаром, не скан.')+
see(('pl-document','Логотип на документі'),('bo-posters','Афіші')))

# ---------- Афіші ----------
post=art(297,420,em('15cqw')+'<div style="margin-top:12%"><div style="font-size:4.6cqw;font-weight:700;color:var(--cta);text-transform:uppercase;letter-spacing:.06em">Науково-практична конференція</div><div style="font-size:10cqw;font-weight:800;line-height:1.05;margin-top:2cqw">Цифрові технології в освіті 2027</div></div><div style="margin-top:auto;display:grid;gap:2cqw;font-size:4.4cqw"><div><b>15–16 травня</b><br><span style="color:var(--brand-ice)">онлайн і в кампусі ХДУ</span></div><div style="background:#fff;color:#1E293B;padding:3cqw;border-radius:2cqw;font-size:3.6cqw">Реєстрація до 1 травня<br><b>conf.kspu.edu</b></div></div>',240)
ban=art(1200,630,'<div style="display:flex;justify-content:space-between;align-items:flex-start">'+em('11cqw')+'<span style="font-size:2.8cqw;font-weight:700;background:var(--cta);color:var(--on-cta);padding:1cqw 2.4cqw;border-radius:99px">15–16 травня</span></div><div style="margin-top:auto;font-size:6cqw;font-weight:800;line-height:1.1;max-width:75%">Цифрові технології в освіті 2027</div>',380)
page('bo-posters','Афіші і банери подій','Друкована афіша А3/А4 і банер 1200×630 для сайту й соцмереж',
B_BB+' '+B_NEW+lead('Афіша має відповісти на три питання з відстані трьох метрів: що, коли, де. Решта дрібніше або за QR-кодом.')+
facts([('Друк','А3 або А4 книжкова, 300 dpi, CMYK з брендбука','bb'),('Екран','1200×630 (сайт, Facebook, Telegram)','new'),('Ієрархія','Назва → дата → місце → реєстрація','new')])+
demo('Афіша і банер',frame((post,'Афіша А3'),(ban,'Банер 1200×630')))+
rules('Назва події найбільша: 8–10 % ширини.','Дата і місце другі за розміром.','QR-код не менший за 2×2 см, поруч адреса текстом.','Логотипи партнерів унизу в один ряд, після емблеми ХДУ (див. <a href="@@logo-cobrand">Спільні логотипи</a>).','На сайті афіша лише ілюстрація: текст події пишіть текстом (див. <a href="@@tpl-event">Шаблон події</a>).')+
see(('tpl-event','Шаблон події'),('banners','Банери на сайті'),('tool-cover','Генератор обкладинок')))

# ---------- Відео ----------
v1=art(16,9,'<div style="display:flex;flex-direction:column;align-items:center;justify-content:center;height:100%;gap:2cqw">'+em('16cqw')+'<div style="font-size:3.4cqw;letter-spacing:.08em;text-transform:uppercase;color:var(--brand-ice)">Херсонський державний університет</div></div>',260)
v2=art(16,9,'<div style="margin-top:auto;background:rgba(22,49,92,.92);padding:2.4cqw 3cqw;border-left:1.2cqw solid var(--cta);border-radius:1cqw;max-width:70%"><div style="font-size:4cqw;font-weight:700">Олена Коваль</div><div style="font-size:2.8cqw;color:var(--brand-ice)">доцентка кафедри комп\'ютерних наук</div></div>',260,'linear-gradient(135deg,#475569,#8E8F91)')
v3=art(16,9,'<div style="margin-top:auto;text-align:center;font-size:3.6cqw;background:rgba(0,0,0,.72);padding:1.4cqw 2cqw;border-radius:1cqw;align-self:center">Найважче було протестувати застосунок з реальними школярами</div>',260,'linear-gradient(135deg,#475569,#8E8F91)')
page('bo-video','Відео','Заставка, титр з ім\'ям, субтитри і фінальний кадр',
B_NEW+lead('Відео підрозділів на YouTube-каналі ХДУ і в соцмережах впізнаються за однаковими заставкою, титрами і фінальним кадром.')+
facts([('Заставка','До 3 с: емблема на синьому','new'),('Титр','Ім\'я і посада, лівий нижній кут, 4–5 с','new'),('Субтитри','Обовʼязково для відео з мовленням (WCAG 1.2.2)','sg'),('Фінал','Емблема, kspu.edu, 3–5 с','new')])+
demo('Кадри',frame((v1,'Заставка'),(v2,'Титр з ім\'ям'),(v3,'Субтитр')))+
rules('Заставка не довша за 3 секунди, без музики гучнішої за голос.','Титр з\'являється, коли людина вперше говорить.','Субтитри: до 2 рядків, до 42 знаків у рядку, біле на напівпрозорому чорному.','Для YouTube завантажуйте файл субтитрів .srt, не «впалені» субтитри.','Фінальний кадр: емблема, адреса сайту і, за потреби, заклик (підписатися, зареєструватися).','Музика лише з ліцензією (YouTube Audio Library тощо).')+
see(('video','Відео на сайті'),('video-a11y','Доступність відео'),('bo-stories','Вертикальні відео')))
