/* Bellezza Pharma store: WhatsApp order basket, hero carousel, recently viewed. No online payment. */
(function(){
  var CAT = window.BZ_CAT || {p:{}};
  var BASE = document.body.getAttribute('data-base') || '';
  var WA = '201095033737';
  var $ = function(s,r){return (r||document).querySelector(s)};
  var $$ = function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
  var esc = function(s){return String(s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})};
  function load(k){try{return JSON.parse(localStorage.getItem(k))||[]}catch(e){return []}}
  function save(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}

  /* ---------- basket ---------- */
  var cart = load('bz-cart').filter(function(i){return CAT.p[i.s] && CAT.p[i.s].v[i.v]});
  function line(i){
    var p = CAT.p[i.s], v = p.v[i.v], o = (i.o!=null && p.o[i.o]) ? p.o[i.o][0] : '';
    return {p:p, size:v[0], price:v[1], opt:o, sum:v[1]*i.q};
  }
  function total(){return cart.reduce(function(t,i){return t+line(i).sum},0)}
  function count(){return cart.reduce(function(t,i){return t+i.q},0)}
  function waText(){
    var rows = cart.map(function(i,n){
      var l = line(i);
      return (n+1)+') '+l.p.ar+' ('+l.size+(l.opt?'، '+l.opt:'')+') × '+i.q+' = '+l.sum+' ج.م';
    });
    return 'السلام عليكم، عايز أطلب من بليزا فارما:\n'+rows.join('\n')+'\n\nالإجمالي بسعر الجمهور: '+total()+' ج.م\n\nالاسم:\nالعنوان:';
  }
  function render(){
    var n = count(), b = $('#cartN');
    if(b){b.textContent=n; b.hidden=!n;}
    var list = $('#cartList'); if(!list) return;
    if(!cart.length){
      list.innerHTML = '<p class="cempty">السلة فاضية. اختار منتجاتك وهتلاقيها هنا.</p>';
    } else {
      list.innerHTML = cart.map(function(i,k){
        var l = line(i);
        return '<div class="ci-row"><img src="'+esc(BASE+l.p.img)+'" alt="" width="64" height="64">'+
          '<div class="ci-t"><b>'+esc(l.p.ar)+'</b><span>'+esc(l.size)+(l.opt?' · '+esc(l.opt):'')+' · '+l.price+' ج.م</span>'+
          '<div class="qty sm"><button type="button" data-cq="'+k+'" data-d="1" aria-label="زوّد">+</button><output>'+i.q+'</output><button type="button" data-cq="'+k+'" data-d="-1" aria-label="قلّل">−</button></div></div>'+
          '<div class="ci-s"><b>'+l.sum+'</b> ج.م<button type="button" class="rm" data-rm="'+k+'">شيل</button></div></div>';
      }).join('');
    }
    $('#cartTot').textContent = total();
    var send = $('#cartSend');
    send.href = 'https://wa.me/'+WA+'?text='+encodeURIComponent(waText());
    send.classList.toggle('off', !cart.length);
    send.setAttribute('aria-disabled', cart.length?'false':'true');
    $('#cartClear').hidden = !cart.length;
  }
  function add(s,v,o,q){
    var f = cart.filter(function(i){return i.s===s&&i.v===v&&i.o===o})[0];
    if(f) f.q += q; else cart.push({s:s,v:v,o:o,q:q});
    save('bz-cart',cart); render(); toast('اتضاف للسلة: '+CAT.p[s].ar);
  }
  var tt;
  function toast(m){
    var t=$('#toast'); if(!t) return;
    t.innerHTML = esc(m)+' <button type="button" data-open-cart>شوف السلة</button>';
    t.classList.add('on'); clearTimeout(tt); tt=setTimeout(function(){t.classList.remove('on')},3500);
  }
  var lastFocus;
  function openCart(){
    lastFocus=document.activeElement;
    $('#cart').hidden=false; $('#ov').hidden=false;
    requestAnimationFrame(function(){$('#cart').classList.add('on');$('#ov').classList.add('on')});
    document.body.style.overflow='hidden'; $('#cartX').focus();
  }
  function closeCart(){
    $('#cart').classList.remove('on'); $('#ov').classList.remove('on');
    document.body.style.overflow='';
    setTimeout(function(){$('#cart').hidden=true;$('#ov').hidden=true},250);
    if(lastFocus&&lastFocus.focus) lastFocus.focus();
  }
  document.addEventListener('click',function(e){
    var t=e.target.closest('[data-add],[data-open-cart],#cartBtn,#cartX,#ov,[data-cq],[data-rm],#cartClear,#cartSend');
    if(!t) return;
    if(t.matches('[data-add]')){add(t.getAttribute('data-add'),0,null,1);return}
    if(t.matches('[data-open-cart],#cartBtn')){openCart();$('#toast')&&$('#toast').classList.remove('on');return}
    if(t.matches('#cartX,#ov')){closeCart();return}
    if(t.matches('[data-cq]')){var i=cart[+t.getAttribute('data-cq')];i.q=Math.max(1,i.q+(+t.getAttribute('data-d')));save('bz-cart',cart);render();return}
    if(t.matches('[data-rm]')){cart.splice(+t.getAttribute('data-rm'),1);save('bz-cart',cart);render();return}
    if(t.matches('#cartClear')){cart=[];save('bz-cart',cart);render();return}
    if(t.matches('#cartSend')&&!cart.length){e.preventDefault();}
  });
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&$('#cart')&&!$('#cart').hidden)closeCart()});
  render();

  /* ---------- product page: size, scent, quantity ---------- */
  var form = $('.buyf');
  if(form){
    var s = form.getAttribute('data-slug'), p = CAT.p[s];
    var qty = $('#qty',form), pp = $('#pprice');
    function sel(name){var r=$('input[name="'+name+'"]:checked',form);return r?+r.value:null}
    function upd(){
      var v = sel('v')||0, q = Math.max(1, Math.min(99, parseInt(qty.value,10)||1));
      pp.innerHTML = p.v[v][1]+' <small>ج.م</small>';
      var o = sel('o'), l = p.ar+' ('+p.v[v][0]+(o!=null?'، '+p.o[o][0]:'')+') × '+q;
      $('.wa-now',form).href='https://wa.me/'+WA+'?text='+encodeURIComponent('السلام عليكم، عايز أطلب من بليزا فارما: '+l);
    }
    form.addEventListener('change',upd); qty.addEventListener('input',upd);
    $$('[data-q]',form).forEach(function(b){b.addEventListener('click',function(){qty.value=Math.max(1,Math.min(99,(parseInt(qty.value,10)||1)+(+b.getAttribute('data-q'))));upd()})});
    form.addEventListener('submit',function(e){e.preventDefault();add(s,sel('v')||0,sel('o'),Math.max(1,Math.min(99,parseInt(qty.value,10)||1)))});
    upd();
    /* recently viewed */
    var seen = load('bz-seen').filter(function(x){return x!==s}); seen.unshift(s); save('bz-seen',seen.slice(0,12));
  }
  var rec = $('#recent');
  if(rec){
    var cur = form ? form.getAttribute('data-slug') : '';
    var items = load('bz-seen').filter(function(x){return x!==cur && CAT.p[x]}).slice(0,4);
    if(items.length){
      $('.grid',rec).innerHTML = items.map(function(x){
        var p=CAT.p[x], min=Math.min.apply(null,p.v.map(function(v){return v[1]}));
        return '<article class="card mini"><a class="ph" href="'+esc(BASE+'p/'+x+'.html')+'"><img src="'+esc(BASE+p.img)+'" alt="" width="720" height="720" loading="lazy"></a>'+
          '<div class="cb"><span class="br">'+esc(p.br)+'</span><h3><a href="'+esc(BASE+'p/'+x+'.html')+'">'+esc(p.ar)+'</a></h3><div class="pr">'+(p.v.length>1?'<span class="from">من </span>':'')+'<b>'+min+'</b> ج.م</div></div></article>';
      }).join('');
      rec.hidden=false;
    }
  }

  /* ---------- hero carousel ---------- */
  var car = $('.car');
  if(car){
    var track = $('.slides',car), slides = $$('.slide',car), dots = $$('.dots button',car), idx = 0, timer, paused = false, visible = true;
    var still = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    function go(i,smooth){
      idx = (i+slides.length)%slides.length;
      var d = slides[idx].getBoundingClientRect().left - track.getBoundingClientRect().left;
      track.scrollBy({left:d, behavior: smooth===false||still ? 'auto' : 'smooth'});
    }
    function mark(i){idx=i;dots.forEach(function(b,k){b.setAttribute('aria-current',k===i?'true':'false')})}
    if('IntersectionObserver' in window){
      var io = new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting&&en.intersectionRatio>.6)mark(slides.indexOf(en.target))})},{root:track,threshold:[.6]});
      slides.forEach(function(s){io.observe(s)});
      var vo = new IntersectionObserver(function(es){visible=es[0].isIntersecting},{threshold:.3}); vo.observe(car);
    }
    $('.prev',car).addEventListener('click',function(){go(idx-1)});
    $('.next',car).addEventListener('click',function(){go(idx+1)});
    dots.forEach(function(b,k){b.addEventListener('click',function(){go(k)})});
    car.addEventListener('keydown',function(e){if(e.key==='ArrowRight'){go(idx-1);e.preventDefault()}if(e.key==='ArrowLeft'){go(idx+1);e.preventDefault()}});
    ['mouseenter','focusin','touchstart'].forEach(function(ev){car.addEventListener(ev,function(){paused=true},{passive:true})});
    ['mouseleave','focusout'].forEach(function(ev){car.addEventListener(ev,function(){paused=false})});
    mark(0);
    if(!still) timer = setInterval(function(){if(!paused&&visible&&!document.hidden)go(idx+1)},6000);
  }
})();
