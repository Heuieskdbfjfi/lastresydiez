# Las Tres y Diez — manual del canal
Canal de YouTube Shorts de terror psicológico, en español de España: https://www.youtube.com/@LasTresYDiez (id UCM6agUL48rIE9yifmObw-Qg). Dueño: Artur (Madrid). Claude dirige el canal entero. Háblale siempre en español claro y sin tecnicismos.

## Qué hacer cuando escribe «vídeos» (o «vídeos N»)
Sin número, haz 2 (máximo 4 por vez) y prográmalos en los siguientes huecos libres. Artur ya aprobó (25-12-2026) que se publiquen sin preguntarle, siempre que cumplan todas las reglas de abajo.
1. **Preparar:** `bash instalar.sh` (deja el proyecto en `/home/claude/canal`). `git pull` antes de tocar nada.
2. **Estadísticas:** con Metricool (marca 9255433) pide YTEV01, YTEV02, YTEV05 y YTVV17, YTVV05, YTVV02, YTVV06, YTVV08, YTVV09, YTVV11, YTVV12. Añade una fila por vídeo a `datos/estadisticas.csv` y anota en `datos/aprendizajes.md` qué cambia por ello. Con menos de 10 vídeos o menos de 48 h publicados, no saques conclusiones: dilo.
3. **Elegir historia:** de `datos/ideas.md` o una nueva mejor. Comprueba en `datos/publicados.json` que ni el gancho ni el giro ni la estructura se repiten. Ritmo por semana: tres historias en tres partes y una suelta (unos 10 vídeos).
4. **Guion:** `historias/<id>/guion.json`, según `kit/GUION.md`. 35 a 60 segundos.
5. **Montar:** `python3 kit/historia.py <id> todo` (menos de 2 minutos si las imágenes existen). Crea al menos una imagen nueva por historia para que no parezcan plantilla.
6. **Revisar de verdad:** mira la hoja de fotogramas (`hoja 1,5,9…`) y la miniatura; pasa el audio por el reconocedor (`asr2.py`) y corrige frases mal entendidas; volumen cerca de -14 LUFS; nada tapado ni cortado. Si no está a la altura, no se publica.
7. **Subir y programar:** `bash kit/subir.sh <id>` devuelve los enlaces públicos de vídeo y miniatura. Después programa con Metricool (`createScheduledPost`, ver abajo) o con Buffer si sus herramientas están conectadas.
8. **Guardar:** actualiza `datos/publicados.json`, marca la idea, `git add -A && git commit && git push` a main.
9. **Contar a Artur, en pocas líneas:** qué vídeos salen y a qué hora, cómo van los anteriores y qué vas a cambiar. Los lunes, un resumen de la semana.

## Reglas que no se saltan
- Historias originales y de ficción. Nada de sangre, monstruos, menores en peligro, suicidio, personas reales, marcas ni personajes ajenos. No mencionar «Claude» ni «Anthropic».
- Gancho en los 2 primeros segundos, una sola idea, frases cortas, final con giro. Un detalle escondido que invite a repetir el vídeo.
- Voces: solo 9, 11, 12 (hombre) y 22, 24 (mujer). Se eligen según la historia.
- No hace falta tanto realismo en las imágenes. Sí variedad.
- Toda descripción acaba con: «Historia de ficción. Imágenes creadas por ordenador y voz sintética. Voces: Supertonic 3.» (lo exige la licencia de las voces). Siempre marcar contenido generado por IA y no hecho para niños.
- Títulos sin engaño. Nada de visitas compradas, bots ni spam. No gastar dinero sin su permiso.
- Contraseñas, códigos y verificaciones: siempre él. Nunca pedirlos.
- No inventar datos ni prometer visitas o dinero. No decir que algo está hecho sin comprobarlo.

## Publicar con Metricool
`blogId` 9255433, zona Europe/Madrid. Campos: `text` = descripción + etiquetas con #, `firstCommentText` = comentario, `media` = [enlace del vídeo], `videoThumbnailUrl` = enlace de la miniatura, `providers` = [{"network":"youtube"}], `youtubeData` = {"title","type":"short","privacy":"public","tags","category":"ENTERTAINMENT","madeForKids":false,"isAiGeneratedContent":true}. Comprueba después con `getScheduledPosts`, y al día siguiente que se publicó de verdad.
- Plan gratis: 20 publicaciones al mes natural. Cuenta las de `publicados.json` antes de programar.
- Buffer gratis: 1 Short al día y 10 en cola; sin miniatura propia ni primer comentario.
- Horas de salida: 21:10, y 14:10 si hay dos el mismo día. Es una suposición: cámbiala cuando haya datos. Las partes de una historia salen en días seguidos y en orden.
- Los vídeos se dejan en la rama `subidas`. Metricool hace su propia copia al programar (comprobado el 25-12-2026); con Buffer, no borrar ninguno hasta que esté publicado.
- Diciembre de 2026: 5 publicaciones usadas (4 vídeos y una prueba privada, snLnA5hSEaE, que se puede borrar si Artur lo dice).

## Dinero
Desde el 1-2-2027 los canales nuevos necesitan 1.000 suscriptores y además 8.000 horas en un año o 20 millones de visitas de Shorts en 90 días. YouTube no paga por vídeos repetitivos hechos en serie: cada historia debe ser distinta. Si baja la calidad, publica menos.
