document.querySelectorAll('form.sub').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();var i=f.querySelector('input'),n=f.nextElementSibling;
if(!i.value||!/^\S+@\S+\.\S+$/.test(i.value)){n.textContent='Escribe un correo válido.';i.focus();return;}
n.textContent='Formulario pendiente de conectar al servicio de correo.';});});
document.querySelectorAll('form.contact').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();var n=f.querySelector('.cmsg'),b=f.querySelector('button'),k=f.querySelector('[name=access_key]').value;
if(!f.checkValidity()){f.reportValidity();return;}
if(k==="PENDIENTE"){n.textContent='Formulario pendiente de activar.';return;}
b.disabled=true;n.textContent='Enviando…';
fetch('https://api.web3forms.com/submit',{method:'POST',headers:{'Accept':'application/json'},body:new FormData(f)}).then(function(r){return r.json()}).then(function(d){if(d.success){f.reset();n.textContent='Mensaje enviado. Te respondo en cuanto pueda.';}else{n.textContent='No se ha podido enviar. Inténtalo de nuevo o escríbeme por LinkedIn.';}b.disabled=false;}).catch(function(){n.textContent='No se ha podido enviar. Inténtalo de nuevo o escríbeme por LinkedIn.';b.disabled=false;});});});