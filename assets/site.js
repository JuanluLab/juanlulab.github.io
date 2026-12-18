document.querySelectorAll('form.sub').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();var i=f.querySelector('input'),n=f.nextElementSibling;
if(!i.value||!/^\S+@\S+\.\S+$/.test(i.value)){n.textContent='Escribe un correo válido.';i.focus();return;}
n.textContent='Formulario pendiente de conectar al servicio de correo.';});});