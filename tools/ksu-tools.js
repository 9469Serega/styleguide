/* Стайлгайд ХДУ, розширення 2026-12: інструменти гайда.
   Генератор обкладинок, перевірка контрасту, конструктор сторінки, генератор підпису листа.
   Працює повністю в браузері, нічого не надсилає. */
(function(){
  'use strict';
  function $(r,s){return r.querySelector(s)}
  function val(r,f){var el=$(r,'[data-f="'+f+'"]');return el?el.value:''}
  function copyText(t,rich,msg){
    function ok(){if(msg)msg.textContent='Скопійовано.'}
    function fail(){if(msg)msg.textContent='Не вдалося скопіювати автоматично: виділіть і скопіюйте вручну (Ctrl+C).'}
    try{
      if(rich&&window.ClipboardItem){navigator.clipboard.write([new ClipboardItem({'text/html':new Blob([t],{type:'text/html'}),'text/plain':new Blob([rich],{type:'text/plain'})})]).then(ok,fail);return}
      navigator.clipboard.writeText(t).then(ok,fail);
    }catch(e){fail()}
  }
  function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}

  /* ---------- 1. Генератор обкладинок ---------- */
  document.querySelectorAll('[data-tool="cover"]').forEach(function(box){
    var cv=$(box,'canvas'),ctx=cv.getContext('2d'),emb=document.querySelector('img[data-emblem]'),warn=$(box,'[data-warn]');
    var font='Montserrat, "Segoe UI", Arial, sans-serif';
    function wrap(text,maxW,size,weight){
      ctx.font=weight+' '+size+'px '+font;var words=text.split(/\s+/),lines=[],cur='';
      words.forEach(function(w){var t=cur?cur+' '+w:w;if(ctx.measureText(t).width>maxW&&cur){lines.push(cur);cur=w}else cur=t});
      if(cur)lines.push(cur);return lines;
    }
    function draw(){
      var f=val(box,'fmt').split('x'),W=+f[0],Hh=+f[1],bg=val(box,'bg');
      cv.width=W;cv.height=Hh;
      var dark=bg!=='white';
      if(bg==='grad'){var g=ctx.createLinearGradient(0,0,W,Hh);g.addColorStop(0,'#16315C');g.addColorStop(.6,'#1E3A8A');g.addColorStop(1,'#005395');ctx.fillStyle=g}
      else ctx.fillStyle=bg==='navy'?'#16315C':'#FFFFFF';
      ctx.fillRect(0,0,W,Hh);
      var story=Hh/W>1.6,pad=Math.round(W*.07),top=story?250:pad,bottom=story?340:pad;
      var ew=Math.round(Math.min(W,Hh)*.15);
      if(dark){ctx.fillStyle='#FFFFFF';ctx.beginPath();ctx.arc(pad+ew/2,top+ew/2,ew/2+ew*.06,0,Math.PI*2);ctx.fill()}
      if(emb&&emb.complete&&emb.naturalWidth)ctx.drawImage(emb,pad,top,ew,ew);
      var badge=val(box,'badge').trim();
      if(badge){var bs=Math.round(W*.035);ctx.font='700 '+bs+'px '+font;var bw=ctx.measureText(badge).width+bs*1.6,bh=bs*2;
        ctx.fillStyle='#F59E0B';var bx=W-pad-bw,by=top+ew/2-bh/2;ctx.beginPath();ctx.roundRect(bx,by,bw,bh,bh/2);ctx.fill();ctx.fillStyle='#1E293B';ctx.textBaseline='middle';ctx.fillText(badge,bx+bs*.8,by+bh/2)}
      var wide=W/Hh>1.5,ts=Math.round(W*(wide?.055:.085)),ks=Math.round(W*(wide?.024:.038)),ss=Math.round(W*(wide?.026:.042));
      var maxW=W-pad*2-(wide?W*.15:0);
      var tl=wrap(val(box,'title'),maxW,ts,'800').slice(0,4),sl=wrap(val(box,'sub'),maxW,ss,'500').slice(0,2),kk=val(box,'kicker').toUpperCase();
      var lh=ts*1.12,total=(kk?ks*1.8:0)+tl.length*lh+(sl.length?ss*.6+sl.length*ss*1.35:0);
      var y=Hh-bottom-total;ctx.textBaseline='top';
      if(kk){ctx.font='700 '+ks+'px '+font;ctx.fillStyle='#F59E0B';ctx.fillText(kk,pad,y);y+=ks*1.8}
      ctx.font='800 '+ts+'px '+font;ctx.fillStyle=dark?'#FFFFFF':'#1E3A8A';tl.forEach(function(l){ctx.fillText(l,pad,y);y+=lh});
      if(sl.length){y+=ss*.6;ctx.font='500 '+ss+'px '+font;ctx.fillStyle=dark?'#C7E0F4':'#475569';sl.forEach(function(l){ctx.fillText(l,pad,y);y+=ss*1.35})}
      var w=[],words=val(box,'title').trim().split(/\s+/).filter(Boolean).length;
      if(words>7)w.push('Заголовок '+words+' слів: краще до 7.');
      if(tl.length>=4)w.push('Заголовок не вміщується: скоротіть.');
      if(!val(box,'title').trim())w.push('Додайте заголовок.');
      warn.innerHTML=w.length?w.map(function(x){return '<li class="bad">'+esc(x)+'</li>'}).join(''):'<li class="ok">Відповідає правилам дописів.</li>';
    }
    box.querySelectorAll('input,select').forEach(function(el){el.addEventListener('input',draw)});
    if(emb&&!emb.complete)emb.addEventListener('load',draw);
    if(document.fonts&&document.fonts.ready)document.fonts.ready.then(draw);
    draw();
    $(box,'[data-act="png"]').addEventListener('click',function(){
      try{var a=document.createElement('a');a.download='ksu-cover-'+val(box,'fmt')+'.png';a.href=cv.toDataURL('image/png');a.click()}
      catch(e){warn.innerHTML='<li class="bad">Браузер не дозволив зберегти файл з диска. Відкрийте гайд в інтернеті.</li>'}
    });
  });

  /* ---------- 2. Контраст ---------- */
  function lum(h){h=h.replace('#','');var c=[0,2,4].map(function(i){var v=parseInt(h.substr(i,2),16)/255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)});return .2126*c[0]+.7152*c[1]+.0722*c[2]}
  function norm(h){h=(h||'').trim();if(!h)return '';if(h[0]!=='#')h='#'+h;return /^#[0-9a-fA-F]{6}$/.test(h)?h.toUpperCase():null}
  document.querySelectorAll('[data-tool="contrast"]').forEach(function(box){
    var out=$(box,'[data-out]'),rt=$(box,'[data-ratio]'),res=$(box,'[data-res]');
    function run(){
      var fx=norm(val(box,'fgx')),bx=norm(val(box,'bgx'));
      var fg=fx||val(box,'fg'),bg=bx||val(box,'bg');
      if(fx===null||bx===null){res.innerHTML='<li class="bad">HEX має бути у форматі #1E293B</li>';return}
      out.style.color=fg;out.style.background=bg;
      var a=lum(fg),b=lum(bg),r=(Math.max(a,b)+.05)/(Math.min(a,b)+.05);
      rt.textContent=r.toFixed(2)+':1';
      function li(ok,t){return '<li class="'+(ok?'ok':'bad')+'">'+(ok?'Так':'Ні')+': '+t+'</li>'}
      res.innerHTML=li(r>=4.5,'AA для звичайного тексту (4,5:1)')+li(r>=3,'AA для великого тексту і іконок (3:1)')+li(r>=7,'AAA для звичайного тексту (7:1)');
    }
    box.querySelectorAll('input,select').forEach(function(el){el.addEventListener('input',run)});run();
  });

  /* ---------- 3. Конструктор сторінки ---------- */
  document.querySelectorAll('[data-tool="builder"]').forEach(function(box){
    var B=JSON.parse(document.getElementById('pb-blocks').textContent),list=$(box,'[data-list]'),ord=$(box,'[data-order]'),out=$(box,'[data-out]'),msg=$(box,'[data-msg]');
    var order=[].slice.call(list.querySelectorAll('input:checked')).map(function(i){return i.value});
    function render(){
      ord.innerHTML=order.map(function(k,i){return '<li><span>'+esc(B[k][0])+'</span> <button type="button" class="ksu-chip" data-up="'+i+'" aria-label="Вище: '+esc(B[k][0])+'"'+(i?'':' disabled')+'>↑</button> <button type="button" class="ksu-chip" data-down="'+i+'" aria-label="Нижче: '+esc(B[k][0])+'"'+(i<order.length-1?'':' disabled')+'>↓</button></li>'}).join('');
      out.innerHTML=order.length?order.map(function(k){return B[k][1]}).join('\n'):'<p style="color:var(--on-surface-variant)">Оберіть блоки ліворуч.</p>';
    }
    list.addEventListener('change',function(ev){var v=ev.target.value;if(ev.target.checked)order.push(v);else order=order.filter(function(x){return x!==v});render()});
    ord.addEventListener('click',function(ev){var b=ev.target.closest('button');if(!b)return;var i=+(b.dataset.up||b.dataset.down),j=b.dataset.up!==undefined?i-1:i+1;var t=order[i];order[i]=order[j];order[j]=t;render();var nb=ord.querySelectorAll('button')[j*2+(b.dataset.up!==undefined?0:1)];if(nb&&!nb.disabled)nb.focus()});
    $(box,'[data-act="copy"]').addEventListener('click',function(){
      var html=order.map(function(k){return '<!-- '+B[k][0]+' -->\n'+B[k][1]}).join('\n\n');
      copyText(html,null,msg);
    });
    render();
  });

  /* ---------- 4. Підпис листа ---------- */
  document.querySelectorAll('[data-tool="signature"]').forEach(function(box){
    var out=$(box,'.tool-sig__out'),msg=$(box,'.tool-sig__msg');
    var logo=new URL((document.querySelector('.site-header__logo img')||{}).src||'img/logo-main-color.webp',location.href).href;
    function html(){
      var n=esc(val(box,'name')),r=esc(val(box,'role')),u=esc(val(box,'unit')),m=esc(val(box,'mail')),t=esc(val(box,'tel'));
      return '<table cellpadding="0" cellspacing="0" style="font-family:Montserrat,Segoe UI,Arial,sans-serif;font-size:13px;color:#1E293B;line-height:1.45"><tr>'+
        '<td style="padding-right:12px;vertical-align:top"><a href="https://kspu.edu/"><img src="'+logo+'" width="48" height="48" alt="ХДУ"></a></td>'+
        '<td style="border-left:2px solid #F59E0B;padding-left:12px;vertical-align:top"><b style="font-size:14px;color:#1E3A8A">'+n+'</b><br>'+r+'<br>'+u+'<br>Херсонський державний університет<br>'+
        '<a href="mailto:'+m+'" style="color:#1E3A8A">'+m+'</a>'+(t?' · '+t:'')+' · <a href="https://kspu.edu/" style="color:#1E3A8A">kspu.edu</a></td></tr></table>';
    }
    function plain(){return [val(box,'name'),val(box,'role'),val(box,'unit'),'Херсонський державний університет',val(box,'mail')+(val(box,'tel')?' · '+val(box,'tel'):'')+' · kspu.edu'].join('\n')}
    function run(){out.innerHTML=html()}
    box.querySelectorAll('input').forEach(function(el){el.addEventListener('input',run)});run();
    $(box,'[data-act="copy-rich"]').addEventListener('click',function(){copyText(html(),plain(),msg)});
    $(box,'[data-act="copy-html"]').addEventListener('click',function(){copyText(html(),null,msg)});
  });
})();
