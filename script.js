(function(){
  var d=document,$=function(s,r){return (r||d).querySelector(s)},$$=function(s,r){return Array.prototype.slice.call((r||d).querySelectorAll(s))};
  var cfg=window.SK_CONFIG||{};
  // header + menu
  var hdr=$('.site-header'),btn=$('.menu-btn'),nav=$('#nav');
  function sc(){hdr.classList.toggle('scrolled',window.scrollY>8)}sc();window.addEventListener('scroll',sc,{passive:true});
  btn.addEventListener('click',function(){var o=nav.classList.toggle('open');btn.setAttribute('aria-expanded',o)});
  $$('#nav a').forEach(function(a){a.addEventListener('click',function(){nav.classList.remove('open');btn.setAttribute('aria-expanded',false)})});
  // reveal
  var rv=$$('.reveal');
  if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});rv.forEach(function(el){io.observe(el)})}else rv.forEach(function(el){el.classList.add('in')});
  // lightbox
  var lb=$('#lightbox'),lbi=$('img',lb),lbc=$('figcaption',lb),items=$$('[data-lb]'),cur=0,last=null;
  function show(i){cur=(i+items.length)%items.length;var im=$('img',items[cur]);lbi.src=im.getAttribute('data-full');lbi.alt=im.alt;var f=items[cur].closest('figure').querySelector('figcaption');lbc.textContent=f?Array.prototype.map.call(f.childNodes,function(n){return n.textContent}).join(' · '):''}
  function open(i){last=d.activeElement;show(i);lb.hidden=false;d.body.style.overflow='hidden';$('.lb-close',lb).focus()}
  function close(){lb.hidden=true;lbi.removeAttribute('src');d.body.style.overflow='';if(last)last.focus()}
  items.forEach(function(b,i){b.addEventListener('click',function(){open(i)})});
  if(items.length<2){$('.lb-prev',lb).style.display=$('.lb-next',lb).style.display='none'}
  $('.lb-close',lb).addEventListener('click',close);$('.lb-prev',lb).addEventListener('click',function(){show(cur-1)});$('.lb-next',lb).addEventListener('click',function(){show(cur+1)});
  lb.addEventListener('click',function(e){if(e.target===lb)close()});
  d.addEventListener('keydown',function(e){if(lb.hidden)return;if(e.key==='Escape')close();if(e.key==='ArrowLeft')show(cur-1);if(e.key==='ArrowRight')show(cur+1)});
  // audience buttons preselect form
  $$('[data-audience]').forEach(function(a){a.addEventListener('click',function(){var r=$('input[name=audience][value="'+a.getAttribute('data-audience')+'"]');if(r)r.checked=true})});
  // form
  var f=$('#enquiry-form');if(!f)return;
  var st=$('.form-status',f),sb=$('button[type=submit]',f);
  function msg(t,c){st.textContent=t;st.className='form-status '+(c||'')}
  f.addEventListener('submit',function(e){
    e.preventDefault();msg('');
    var bad=null;$$('[required]',f).forEach(function(el){var ok=el.type==='checkbox'?el.checked:el.type==='radio'?!!$('input[name='+el.name+']:checked',f):el.value.trim()!=='';if(el.type==='email')ok=ok&&/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(el.value);el.setAttribute('aria-invalid',ok?'false':'true');if(!ok&&!bad)bad=el});
    if(bad){bad.focus();msg('Please complete the highlighted fields.','err');return}
    var fd=new FormData(f);if(fd.get('website'))return; // honeypot
    var data={};fd.forEach(function(v,k){data[k]=v});data.page=location.href;data.submitted_at=new Date().toISOString();
    if(!cfg.ENQUIRY_ENDPOINT){ // fallback: open email client
      var body=Object.keys(data).filter(function(k){return !/^(website|consent|page|submitted_at)$/.test(k)&&data[k]}).map(function(k){return k+': '+data[k]}).join('\n');
      location.href='mailto:'+cfg.FALLBACK_EMAIL+'?subject='+encodeURIComponent('Enquiry from '+data.name)+'&body='+encodeURIComponent(body);
      msg('Your email app should open with your enquiry ready to send.','ok');return}
    sb.disabled=true;sb.textContent='Sending…';
    var p=new URLSearchParams();Object.keys(data).forEach(function(k){p.append(k,data[k])});
    fetch(cfg.ENQUIRY_ENDPOINT,{method:'POST',mode:'no-cors',body:p}).then(function(){
      f.reset();msg('Thank you. Your enquiry is in, and a confirmation is on its way to your inbox.','ok');sb.textContent='Sent'
    }).catch(function(){sb.disabled=false;sb.textContent='Send enquiry';msg('Something went wrong. Please email '+cfg.FALLBACK_EMAIL+' instead.','err')});
  });
})();
