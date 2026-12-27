# Posts de los regalos 2 a 12 (sin publicar)

> **Desde el 27-12-2026 los regalos 1, 2 y 3 se publican solos** (8-2, 29-3 y 17-5 de 2027 a las 12:00) con `.github/publicar.py` y `.github/entradas.json` de `main`. No hay que publicarlos a mano; solo comprobar que se ven. Para automatizar otro, añadirlo a `entradas.json`. Las automatizaciones 1, 2 y 3 de MailerLite ya están encendidas. Láminas de Instagram en `instagram/`.

Para publicar el regalo N desde `main`:
1. `git checkout borradores-regalos -- blog/<slug> assets/posts/regalo-NN-*`
2. Añadir la tarjeta en blog/index.html, la entrada en feed.xml y la URL en sitemap.xml.
3. Encender su automatización en MailerLite, commit y push.

## Regalo 1 (retirado de la web el 24-12-2026; sale el 8-2-2027 a las 13:00, antes de X 13:15 y LinkedIn 13:30)

El post está en `blog/estadistica-de-resultados-excel-gratis` de esta rama, con fecha 8-2-2027. Para volver a ponerlo en `main`:
1. `git checkout borradores-regalos -- blog/estadistica-de-resultados-excel-gratis`
2. Recuperar las tarjetas y enlaces deshaciendo el commit "Retirar Estadística de resultados hasta el 8 de febrero" (`git show` de ese commit), con fecha 8-2-2027 y como entrada más reciente.
3. Revisar la navegación Anterior/Siguiente del post y comprobar que la automatización del regalo 1 sigue encendida.

## Comprobaciones el día de cada lanzamiento (regalos 1 a 12), antes de las 13:15

Hacerlas siempre al publicar el post, sin esperar a que Juanlu lo pida:
1. MailerLite: la automatización "Regalo N (v2)" está `active` y el formulario del post es el del regalo N, con `double_optin: false`. Si sigue en true, avisar a Juanlu: se cambia a mano en el panel. El campo `active` del formulario sale en false incluso cuando funciona: no fiarse de él.
2. El botón del correo lleva al Excel del regalo N y ese archivo está en "Cualquier persona con el enlace".
3. Typefully: los dos borradores del regalo N están en `scheduled` (no `planned`), con imagen, y enlazan al post del blog.
4. Pedir a Juanlu que deje su correo en el post y confirme que le llega el Excel.
