(function(){
  var $=function(s,c){return(c||document).querySelector(s)},$$=function(s,c){return[].slice.call((c||document).querySelectorAll(s))};
  // Menú móvil
  var b=$('.burger'),m=$('#menu');
  if(b)b.addEventListener('click',function(){var a=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',String(!a));m.classList.toggle('abierto',!a)});
  // Horario: hoy destacado y abierto/cerrado (hora de España)
  var H={1:[[480,900],[1035,1275]],2:[[480,900],[1035,1275]],3:[[480,900],[1035,1275]],4:[[480,900],[1035,1275]],5:[[480,900],[1035,1275]],6:[[540,900]],0:[[540,900]]};
  var hm=function(x){return Math.floor(x/60)+':'+String(x%60).padStart(2,'0')};
  var ahora=new Date(new Date().toLocaleString('en-US',{timeZone:'Europe/Madrid'})),d=ahora.getDay(),min=ahora.getHours()*60+ahora.getMinutes();
  $$('[data-horario] tr').forEach(function(tr){if(+tr.dataset.d===d)tr.classList.add('hoy')});
  var txt,abierto=false,tr=H[d];
  for(var i=0;i<tr.length;i++){if(min>=tr[i][0]&&min<tr[i][1]){abierto=true;txt='Abierto ahora · cierra a las '+hm(tr[i][1]);break}}
  if(!abierto){var sig=null;for(i=0;i<tr.length;i++)if(min<tr[i][0]){sig='hoy a las '+hm(tr[i][0]);break}
    if(!sig){var nd=(d+1)%7;sig='mañana a las '+hm(H[nd][0][0])}
    txt='Cerrado ahora · abre '+sig}
  $$('[data-estado]').forEach(function(e){e.querySelector('.punto').classList.toggle('no',!abierto);e.querySelector('span:last-child').textContent=txt});
  // Encargos: ticket en vivo y WhatsApp
  var f=$('#pedido');
  if(f){
    var fecha=f.dia,hoy=new Date(ahora);fecha.min=hoy.toISOString().slice(0,10);
    var esc=function(s){var d=document.createElement('div');d.textContent=s;return d.innerHTML};
    var fmt=function(v){if(!v)return'—';var p=v.split('-');return p[2]+'/'+p[1]+'/'+p[0]};
    var pinta=function(){
      var sel=$$('input[name=p]:checked',f).map(function(i){return i.value}),det=f.detalle.value.trim();
      $('#t-lineas').innerHTML=sel.length||det?sel.map(function(s){return'<div class="l"><span>'+esc(s)+'</span><span>1</span></div>'}).join('')+(det?'<p style="margin:8px 0 0">'+esc(det)+'</p>':''):'<p class="vacio">Marca lo que quieres y aparecerá aquí.</p>';
      $('#t-dia').textContent=fmt(fecha.value)+(f.hora.value?' '+f.hora.value:'');$('#t-nom').textContent=f.nombre.value.trim()||'—';
    };
    f.addEventListener('input',pinta);f.addEventListener('change',pinta);
    f.addEventListener('submit',function(e){e.preventDefault();var er=$('#error');
      var sel=$$('input[name=p]:checked',f).map(function(i){return i.value}),det=f.detalle.value.trim();
      if(!sel.length&&!det){er.textContent='Marca algún producto o escribe qué quieres encargar.';return}
      if(!fecha.value){er.textContent='Elige el día en que pasarás a recogerlo.';fecha.focus();return}
      if(!f.nombre.value.trim()||f.tel.value.replace(/\D/g,'').length<9){er.textContent='Escribe tu nombre y un teléfono para que podamos confirmarte el encargo.';return}
      er.textContent='';
      var msg='Hola, quiero hacer un encargo:\n'+(sel.length?'- '+sel.join('\n- ')+'\n':'')+(det?det+'\n':'')+'Recogida: '+fmt(fecha.value)+(f.hora.value?' sobre las '+f.hora.value:'')+'\nNombre: '+f.nombre.value.trim()+'\nTeléfono: '+f.tel.value.trim();
      location.href='https://wa.me/34673120771?text='+encodeURIComponent(msg)});
  }

  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  // Fotos que aparecen al llegar (Pan y dulces)
  var ap=$$('.aparece');
  if(ap.length){if(reduce||!('IntersectionObserver' in window))ap.forEach(function(e){e.classList.add('visto')});else{var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('visto');io.unobserve(e.target)}})},{rootMargin:'0px 0px -10% 0px'});ap.forEach(function(e,i){e.style.transitionDelay=(i%3)*90+'ms';e.querySelector('.marco').style.transitionDelay=(i%3)*90+'ms';io.observe(e)})}}
  // Galería fijada que pasa en horizontal
  var pin=$('[data-pin]');
  if(pin&&!reduce){var pista=$('.pin-pista',pin),barra=$('.pin-barra span',pin),tick=false;
    var mueve=function(){tick=false;var r=pin.getBoundingClientRect(),tot=pin.offsetHeight-innerHeight+72,p=Math.min(1,Math.max(0,-r.top/(tot||1)));
      var max=pista.scrollWidth-innerWidth+40;pista.style.transform='translate3d('+(-p*Math.max(0,max))+'px,0,0)';barra.style.transform='scaleX('+p+')'};
    addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(mueve)}},{passive:true});addEventListener('resize',mueve);mueve()}
  // Anti-caché: si sube la versión, recarga
  var V=(document.querySelector('link[href*="styles.css?v="]')||{}).href;V=V?V.split('v=')[1]:'';
  setInterval(function(){fetch('version.txt?t='+Date.now(),{cache:'no-store'}).then(function(r){return r.text()}).then(function(t){if(V&&t.trim()&&t.trim()!==V)location.reload()}).catch(function(){})},60000);
})();
