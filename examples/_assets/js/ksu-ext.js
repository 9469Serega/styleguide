/* Стайлгайд ХДУ, розширення 2026-12: поведінка нових компонентів (вкладки, фільтри, відлік, форма).
   Без бібліотек. Кожен компонент вмикається сам, якщо його розмітка є на сторінці. */
(function(){
  'use strict';
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- вкладки: WAI-ARIA Tabs, стрілки ←/→, Home/End ---------- */
  document.querySelectorAll('.ksu-tabs').forEach(function(box){
    var tabs=[].slice.call(box.querySelectorAll('[role=tab]'));
    function sel(t,focus){
      tabs.forEach(function(x){var on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;
        var p=document.getElementById(x.getAttribute('aria-controls'));if(p)p.hidden=!on});
      if(focus)t.focus();
    }
    tabs.forEach(function(t,i){
      t.addEventListener('click',function(){if(!t.disabled)sel(t)});
      t.addEventListener('keydown',function(ev){
        var en=tabs.filter(function(x){return !x.disabled}),j=en.indexOf(t),n=null;
        if(ev.key==='ArrowRight')n=en[(j+1)%en.length];
        else if(ev.key==='ArrowLeft')n=en[(j-1+en.length)%en.length];
        else if(ev.key==='Home')n=en[0];else if(ev.key==='End')n=en[en.length-1];
        if(n){ev.preventDefault();sel(n,true)}
      });
    });
  });

  /* ---------- фільтри-чипи: кнопки aria-pressed, елементи з data-tags ---------- */
  document.querySelectorAll('[data-ksu-filter]').forEach(function(box){
    var chips=[].slice.call(box.querySelectorAll('.ksu-chip')),
        items=[].slice.call(document.querySelectorAll(box.getAttribute('data-ksu-filter')+' .ksu-filter-item')),
        out=box.parentElement.querySelector('.ksu-chips__result');
    function apply(){
      var on=chips.filter(function(c){return c.getAttribute('aria-pressed')==='true'&&c.dataset.tag!=='all'}).map(function(c){return c.dataset.tag});
      var n=0;
      items.forEach(function(it){var tags=(it.dataset.tags||'').split(' ');var show=!on.length||on.some(function(t){return tags.indexOf(t)>=0});it.hidden=!show;if(show)n++});
      chips.forEach(function(c){if(c.dataset.tag==='all')c.setAttribute('aria-pressed',on.length?'false':'true')});
      if(out)out.textContent='Показано: '+n+' з '+items.length;
    }
    chips.forEach(function(c){c.addEventListener('click',function(){
      if(c.dataset.tag==='all'){chips.forEach(function(x){x.setAttribute('aria-pressed','false')})}
      else c.setAttribute('aria-pressed',c.getAttribute('aria-pressed')==='true'?'false':'true');
      apply();
    })});
    apply();
  });

  /* ---------- відлік до дати: data-deadline="2027-05-15T10:00:00+03:00" ---------- */
  function plural(n,a,b,c){var m=n%10,h=n%100;return (m===1&&h!==11)?a:(m>=2&&m<=4&&(h<12||h>14))?b:c}
  document.querySelectorAll('.ksu-countdown[data-deadline]').forEach(function(box){
    var end=new Date(box.dataset.deadline).getTime(),u=box.querySelectorAll('.ksu-countdown__units b'),
        lb=box.querySelectorAll('.ksu-countdown__units span'),st=box.querySelector('.ksu-countdown__state');
    if(isNaN(end))return;
    function tick(){
      var s=Math.max(0,Math.floor((end-Date.now())/1000)),d=Math.floor(s/86400),h=Math.floor(s%86400/3600),m=Math.floor(s%3600/60);
      var v=[d,h,m],L=[['день','дні','днів'],['година','години','годин'],['хвилина','хвилини','хвилин']];
      for(var i=0;i<u.length&&i<3;i++){u[i].textContent=v[i];if(lb[i])lb[i].textContent=plural(v[i],L[i][0],L[i][1],L[i][2])}
      box.classList.toggle('ksu-countdown--soon',s>0&&s<3*86400);
      box.classList.toggle('ksu-countdown--closed',s===0);
      if(st&&s===0)st.textContent=box.dataset.closed||'Реєстрацію закрито';
      return s;
    }
    if(tick()>0)setInterval(tick,reduce?60000:30000);
  });

  /* ---------- форма реєстрації: перевірка при надсиланні, підсумок помилок ---------- */
  document.querySelectorAll('form.ksu-regform').forEach(function(f){
    f.noValidate=true;
    var sum=f.querySelector('.ksu-regform__summary'),ok=f.querySelector('.ksu-regform__ok');
    function check(el){
      var box=el.closest('.ksu-field');if(!box)return true;
      var v=el.type==='checkbox'?el.checked:el.value.trim(),msg='';
      if(el.required&&!v)msg=el.dataset.req||'Заповніть це поле';
      else if(v&&el.type==='email'&&!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(el.value))msg='Вкажіть пошту у форматі name@example.com';
      else if(v&&el.pattern&&!new RegExp('^(?:'+el.pattern+')$').test(el.value))msg=el.dataset.pat||'Перевірте формат';
      var err=box.querySelector('.ksu-field__err');if(err)err.textContent=msg;
      box.classList.toggle('is-invalid',!!msg);box.classList.toggle('is-valid',!msg&&!!v&&el.type!=='checkbox');
      el.setAttribute('aria-invalid',msg?'true':'false');
      return !msg;
    }
    f.querySelectorAll('input,select,textarea').forEach(function(el){
      el.addEventListener('blur',function(){if(el.value||el.closest('.is-invalid'))check(el)});
      el.addEventListener('change',function(){if(el.closest('.is-invalid'))check(el)});
    });
    f.addEventListener('submit',function(ev){
      ev.preventDefault();
      var bad=[].slice.call(f.querySelectorAll('input,select,textarea')).filter(function(el){return !check(el)});
      if(bad.length){
        if(sum){sum.hidden=false;sum.innerHTML='<b>Виправте '+bad.length+' '+plural(bad.length,'поле','поля','полів')+':</b><ul>'+bad.map(function(el){var l=f.querySelector('label[for="'+el.id+'"]');return '<li><a href="#'+el.id+'">'+(l?l.textContent.replace('*','').trim():el.name)+'</a></li>'}).join('')+'</ul>';sum.focus()}
        else bad[0].focus();
        return;
      }
      if(sum)sum.hidden=true;
      var b=f.querySelector('[type=submit]');if(b){b.disabled=true;b.textContent='Надсилаємо…'}
      setTimeout(function(){if(ok){ok.hidden=false;ok.focus()}if(b){b.textContent='Надіслано'}},reduce?0:700);
    });
  });
})();
