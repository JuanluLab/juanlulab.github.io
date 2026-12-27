document.querySelectorAll('form.sub').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();var i=f.querySelector('input'),n=f.nextElementSibling;
if(!i.value||!/^\S+@\S+\.\S+$/.test(i.value)){n.textContent='Escribe un correo válido.';i.focus();return;}
var b=f.querySelector('button');b.disabled=true;n.textContent='Enviando…';var fd=new FormData(f);
function ok(){n.textContent=!/208048778766190461/.test(f.action)?'¡Listo! Te he enviado el Excel a tu correo. Si no lo ves, mira en spam.':'¡Listo! Revisa tu correo y confirma la suscripción.';f.reset();b.disabled=false;}
function ko(){n.textContent='No se ha podido enviar. Inténtalo de nuevo o escríbeme desde Contacto.';b.disabled=false;}
fetch(f.action,{method:'POST',body:fd,headers:{'Accept':'application/json'}}).then(function(r){if(!r.ok){ko();return;}return r.json().then(function(d){if(d&&d.success===false){ko();}else{ok();}},ok);}).catch(function(){fetch(f.action,{method:'POST',body:fd,mode:'no-cors'}).then(ok).catch(ko);});});});
document.querySelectorAll('form.contact').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();var n=f.querySelector('.cmsg'),b=f.querySelector('button'),k=f.querySelector('[name=access_key]').value;
if(!f.checkValidity()){f.reportValidity();return;}
if(k==="PENDIENTE"){n.textContent='Formulario pendiente de activar.';return;}
b.disabled=true;n.textContent='Enviando…';
fetch('https://api.web3forms.com/submit',{method:'POST',headers:{'Accept':'application/json'},body:new FormData(f)}).then(function(r){return r.json()}).then(function(d){if(d.success){f.reset();n.textContent='Mensaje enviado. Te respondo en cuanto pueda.';}else{n.textContent='No se ha podido enviar. Inténtalo de nuevo o escríbeme por LinkedIn.';}b.disabled=false;}).catch(function(){n.textContent='No se ha podido enviar. Inténtalo de nuevo o escríbeme por LinkedIn.';b.disabled=false;});});});