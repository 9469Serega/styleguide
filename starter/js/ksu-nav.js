/* Стартовий шаблон «Сайт у стилі ХДУ»: меню, підменю, кнопка «Нагору». */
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
