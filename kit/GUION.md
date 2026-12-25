# Cómo se escribe un guion (`historias/<id>/guion.json`)
Ejemplo completo y probado: `historias/la-nota-de-voz/guion.json`. Cópialo como base, pero cambia la estructura en cada historia.

- `voces`: letras → número de voz (9, 11, 12 hombre; 22, 24 mujer).
- `lineas`: cada frase con `id`, `voz`, `texto`; opcionales `sub` (subtítulo distinto), `antes`/`despues` (pausas en s), `tel` (suena por teléfono, subtítulo verde), `color` (subtítulo verde sin efecto), `efectos` [[nombre, segundo desde el inicio de la frase]], `plano` o `planos` [[segundo, plano]]. Sin plano, sigue el anterior.
- Efectos: golpe, golpes (puerta), crujido, mensaje, vibra, click, llaves, tecla, susto, tono.
- Plano de imagen: `{"img":"p3/lit/x.png","de":[x,y,zoom],"a":[x,y,zoom],"mano":1.5,"luz":[inicio,fin],"grano":9,"noche":0,"tiembla":[segundos]}` (x 0-1080, y 0-1920; `noche` oscurece y enfría).
- Plano de móvil: `{"movil":{...},"zoom":[1,1.06]}` con `v`:
  - `ch2` chat: `nombre`, `ck` hora, `st` estado, `ms` lista de mensajes `{"de":"ot|me","t":"texto","h":"3:10"}`, `{"audio":"0:32","suena":[retardo,inicio,fin]}`, `{"img":"/home/claude/canal/..."}`, `{"esc":1}`; `en`/`hasta` = segundo del plano en que aparece/desaparece.
  - `lock` bloqueo: `h` hora, `d` fecha, `nombre`, `p` texto del aviso, `entra`.
  - `call` llamada: `nombre`, `ck`, `desde` (segundos ya hablados).
  - `not` nota: `nombre` título, `t` texto. `gal`, `ver`, `car` galería, foto y carpetas (textos fijos de «La foto»).
- `{"negro":1}` pantalla negra.
- `fin`: `texto`, `seg` (duración), `tras` (pausa antes del negro).
- `miniatura`: `img`, `lineas` (dos, muy cortas), `etiqueta`, `foco` [x,y,zoom], `brillo`.

Imágenes ya hechas: `p3/foto.png` (hombre dormido visto entre lamas), `p3/sentado.png` (hombre al teléfono en la cama), `p3/puerta.png` (puerta por dentro con cadena), `p3/arm0.png` (armario de noche), y en `p3/lit/`: cuarto, fotos, cerrado, ab00-ab11 (armario abriéndose con mujer), ella (mujer de cerca), llaves, fuera (puerta por fuera), cama0-7 (ocho dormitorios), ret0-2 (retratos), sofa, sofa_mira.
Imágenes nuevas: `p3/room.py` (muebles, luces, cuerpo) y `p3/s5.py`, `s7.py`, `s9.py` como ejemplos; con 720x1280 y 28 muestras salen en 1-3 minutos. No hace falta gran realismo.
