# Cómo se escribe un guion (`historias/<id>/guion.json`)
Ejemplos completos y probados: `historias/*/guion.json`. `kit/ejemplo_generar_guiones.py` muestra cómo escribirlos rápido. Cópialo como base, pero cambia la estructura en cada historia.

- `voces`: letras → número de voz (9, 11, 12 hombre; 22, 24 mujer).
- `lineas`: cada frase con `id`, `voz`, `texto`; opcionales `sub` (subtítulo distinto), `antes`/`despues` (pausas en s), `tel` (suena por teléfono, subtítulo verde), `color` (subtítulo verde sin efecto), `efectos` [[nombre, segundo desde el inicio de la frase]], `plano` o `planos` [[segundo, plano]]. Sin plano, sigue el anterior.
- Efectos: golpe, golpes (puerta), crujido, mensaje, vibra, click, llaves, tecla, susto, tono.
- **Plano dibujado (el estilo del canal):** `{"dibujo":"sofa","p":{...},"de":[x,y,zoom],"a":[x,y,zoom],"luz":[1,1],"cam":{"n":"CAM 6","t":"SALA 6","reloj":[3,10,0]}}` (`cam` solo si es una cámara de vigilancia). Escenarios: sofa, primer (primer plano: `quien` hija|madre|mujer|chico|guardia|otro, `expr` normal|susto|fija|dormido, `mx`,`my` mirada, `sonrisa` 0-1), puerta (`golpes`,`sombra`,`pomo`,`cadena`), pasillo (`var`,`parpadea`,`otro`), control (`on`,`mano`,`otro`,`siete`,`s7`,`guardia`), salon (`otro`), cama (`pose` duerme|sentado, `luz`, `fotos` borrosa|ella, `rendijas`, `quien`), armario (`abre`,`ojos`,`luz`), llaves (`n`). Un parámetro puede moverse: `[[segundo,valor],[segundo,valor]]`. Escenarios nuevos: una función más en `kit/dibujo.py`.
- Plano de imagen (3D antiguo, ya no se usa): `{"img":"p3/lit/x.png","de":[x,y,zoom],"a":[x,y,zoom],"mano":1.5,"luz":[inicio,fin],"grano":9,"noche":0,"tiembla":[segundos]}` (x 0-1080, y 0-1920; `noche` oscurece y enfría).
- Plano de móvil: `{"movil":{...},"zoom":[1,1.06]}` con `v`:
  - `ch2` chat: `nombre`, `ck` hora, `st` estado, `ms` lista de mensajes `{"de":"ot|me","t":"texto","h":"3:10"}`, `{"audio":"0:32","suena":[retardo,inicio,fin]}`, `{"img":"/home/claude/canal/..."}`, `{"esc":1}`; `en`/`hasta` = segundo del plano en que aparece/desaparece.
  - `lock` bloqueo: `h` hora, `d` fecha, `nombre`, `p` texto del aviso, `entra`.
  - `call` llamada: `nombre`, `ck`, `desde` (segundos ya hablados).
  - `not` nota: `nombre` título, `t` texto. `gal`, `ver`, `car` galería, foto y carpetas (textos fijos de «La foto»).
  - `cam` cámara de vigilancia a pantalla completa: `n` nombre, `img` ruta completa, `t` texto pequeño, `reloj` [h,m,s]. `muro`: seis cámaras, `c` lista de `{n,img,on}` (`on` = marco rojo).
- `{"negro":1}` pantalla negra.
- `fin`: `pregunta` siempre «¿Qué prefieres,|A o B?» (la barra parte la línea), `A` y `B` (cortas, en infinitivo, que encajen con «prefieres»), `pie` (texto pequeño), `quien` (personaje que mira las opciones), `voz` «¿Qué prefieres? ¿A, o be?», `seg` 2.8, `tras` 0.45.
- `musica`: `estilo` caja (caja de música), pulso (tensión grave) o piano; `semilla` (número distinto en cada vídeo: cambia la melodía); `volumen` 0.26. Es música propia (`kit/musica.py`), sin derechos de nadie.
- `votada`: `{"letra":"B","texto":"Abrir el armario"}` pone tres segundos el cartel «La opción más votada fue». Solo con votos contados de verdad.
- `nosub`: 1 quita el subtítulo de esa frase; `sub_y` en un plano cambia su altura.
- `miniatura`: `dibujo` y `p` (o `img`), `lineas` (dos, muy cortas), `etiqueta`, `foco` [x,y,zoom], `brillo`.

Imágenes ya hechas: `p3/foto.png` (hombre dormido visto entre lamas), `p3/sentado.png` (hombre al teléfono en la cama), `p3/puerta.png` (puerta por dentro con cadena), `p3/arm0.png` (armario de noche), y en `p3/lit/`: cuarto, fotos, cerrado, ab00-ab11 (armario abriéndose con mujer), ella (mujer de cerca), llaves, fuera (puerta por fuera), cama0-7 (ocho dormitorios), ret0-2 (retratos), sofa, sofa_mira. En `img/`: sala, salamano, saladose (vigilante visto por detrás), casa, casados (hombre en su sofá por detrás), pasillo0-3 (`p3/s10.py`).
Imágenes nuevas: `p3/room.py` (muebles, luces, cuerpo) y `p3/s5.py`, `s7.py`, `s9.py` como ejemplos; con 720x1280 y 28 muestras salen en 1-3 minutos. No hace falta gran realismo.

Escenarios del 27-12-2026: taxi (`otra` segunda bufanda, `movil`), retro (retrovisor: `quien`,`mx`), calle (`luzv`,`otro`,`mano`), sala (sofá y pierna escayolada: `bajo` ojos, `harina`), rellano (`manos`), harina (`n` huellas, `luz`, `otro`), bajo (bajo el sofá: `n`,`ojos`), portal (`otro`,`telefono`), cartel, caja (`abre`,`lara`), abrigo (`suena`). Personajes nuevos en `NV`: viajero, taxista, pata, vecina, lara. Efectos nuevos: corre, pisa. Guiones en `kit/guiones_2026_12_27.py`.

## Escenarios de casos reales (27-12-2026)
`nevera`, `dormjp` (dormitorio con armario; `ojos`), `casa` (policías), `hueco` (escalera con escondite; `corte`), `agujero`, `sol`, `tele` (salón de los 70; `onda`), `antena`. Personajes: solo, sin, manuel, manuelv, juliana, novia, tu, locutor. Los guiones están en `kit/guiones_reales.py`.

## Escenarios del 29-12-2026 (`kit/dibujo3.py`; guiones en `kit/guiones_2026_12_29.py`)
`mapa` (`u` avance del punto, `estado`, `rojo`), `cuarto` (`mano`,`figura`), `playa` (`sale`,`mano`,`arena`), `pisadas` (`n`,`luzp`), `mirilla` (`cerca`,`sonrisa`), `mesa` (Nochevieja: `n` uvas, `luz`, `vela`, `h`,`m`, `invitada`, `quieto`), `cartap` (`fecha`,`lineas`,`ve`,`rayas`), `uvasp` (`n`,`roja`,`sola`,`arruga`), `relojp` (`golpe`,`quieto`), `plaza` (`quieto`,`nuria`), `ascensor` (`piso`,`otro`,`falla`,`sonrisa`), `panel` (`piso`,`per`,`boton`,`pulsa`), `rell6` (`abre`,`puerta`,`sombra`). Personajes: marino, nuria, invitada, lucas. Efectos: campanada, ding, gota, ola, motor, fuegos.
