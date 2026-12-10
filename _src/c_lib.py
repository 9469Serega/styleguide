import html
B_BB='<span class="src src--bb">Брендбук</span>';B_SG='<span class="src src--sg">Стайлгайд</span>';B_NEW='<span class="src src--new">Розширення</span>'
NEW={}
def page(slug,t,d,body):NEW[slug]=dict(t=t,d=d,body=body)
def lead(s):return f'<p class="lead">{s}</p>'
def steps(*a):return '<ol class="steps">'+''.join(f'<li>{x}</li>' for x in a)+'</ol>'
def rules(*a):return '<ol class="rules">'+''.join(f'<li>{x}</li>' for x in a)+'</ol>'
def ul(*a):return '<ul>'+''.join(f'<li>{x}</li>' for x in a)+'</ul>'
def dd(do,dont):return '<div class="dd"><div class="do"><h4>Так</h4><ul>'+''.join(f'<li>{x}</li>' for x in do)+'</ul></div><div class="dont"><h4>Не так</h4><ul>'+''.join(f'<li>{x}</li>' for x in dont)+'</ul></div></div>'
def note(s,k=''):return f'<div class="note{" note--"+k if k else ""}"><p>{s}</p></div>'
def code(s):return '<div class="codewrap"><pre><code>'+html.escape(s.strip('\n'))+'</code></pre></div>'
def table(head,rows):return '<table class="stack"><thead><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table>'
def demo(title,view,src=None):
    c=f'<div class="demo"><div class="demo__bar"><b>{title}</b></div><div class="demo__view">{view}</div></div>'
    return c+(code(src) if src else '')
def h2(s):return f'<h2>{s}</h2>'
def h3(s):return f'<h3>{s}</h3>'
def see(*slugs_titles):return '<p class="see">Див. також: '+' · '.join(f'<a href="@@{s}">{t}</a>' for s,t in slugs_titles)+'</p>'
