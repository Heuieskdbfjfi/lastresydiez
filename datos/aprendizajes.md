# Qué vamos aprendiendo

- 25-12-2026: canal creado, sin vídeos publicados. Aún no hay datos.
- Opinión de Artur: no a los mapas, a los dibujos infantiles ni a las voces robóticas; sí al terror contado con móvil, voz e imágenes oscuras.
- 25-12-2026: Artur descarta el 3D medio realista («queda cutre»). Estilo fijo: muñecos de palo dibujados (`kit/dibujo.py`). Todos los vídeos acaban con una pregunta y dos opciones, A y B.
- 25-12-2026: Artur pide música de fondo, el final «¿Qué prefieres, A o B?» y seguir la historia por la opción más votada. Un Short parecido con 28.000 visitas tenía 1 comentario: al principio habrá pocos votos.
- 27-12-2026: los dos primeros Shorts llevan unas 1.000 visitas cada uno y el canal tiene 9 suscriptores (dato público, menos de 24 h: aún no se sacan conclusiones). Primer vídeo largo: «Alguien alquila una habitación en mi piso. Vivo solo».
- 27-12-2026 (dato de Buffer de las 2:36): «Turno de noche 1» 1.006 visitas, 15 me gusta, 2 comentarios; «La foto 1» 1.059 visitas, 7 me gusta, 1 comentario. Son 2 vídeos y menos de 24 h: sin conclusiones. Metricool aún no da datos por vídeo; Buffer sí (`list_posts` con `includeMetrics`), aunque sin segundos vistos.
- 27-12-2026: esta tarea no tenía navegador en la nube, así que no se podían leer comentarios. Si el 31 pasa lo mismo, las partes 2 votadas salen sin decir que ganó ninguna.
- Palabras que las voces dicen mal: «escayola», «eché», «lo oí». Mejor decirlo de otra manera.
- 27-12-2026: Artur quiere voces nuevas: hombre maduro, grave, castellano, muy expresivo (le gustan Damián, Martin Osborne y Javier de ElevenLabs). Se le han enviado seis propias, A a F (`kit/voces_nuevas/seis.py`). NO usarlas en vídeos hasta que él elija; mientras tanto siguen las 9, 11, 12, 22 y 24. Tampoco copiar las de ElevenLabs.
- 27-12-2026 (15:18): Artur decide dejar las voces como estaban. Siguen las 9, 11, 12, 22 y 24; las de prueba A a F no se usan y no hay que volver a proponerlas si él no lo pide.

- 27-12-2026 (investigación): ideas muy copiadas en YouTube, no usar: «normas para una noche en una casa», «41 horas en un ascensor» (decenas de copias con unas 1.000 visitas). Con mucha demanda: «qué hacer si…» (hay un Short con 14 millones) y vídeos sobre secuestros (1,8 a 2,5 millones). No se encontró ninguno que se juegue a decisiones A o B: esa es nuestra diferencia. La demanda del tema no garantiza nuestras visitas.
- 27-12-2026: Artur abre el canal a casos reales y a «¿qué hacer si…?», sin que tengan que ser de terror. Primera tanda: 4 Shorts a las 17:40 (hueco extra) y el largo «¿Sobrevivirías a un secuestro?». Comparar con las historias inventadas cuando haya 10 vídeos y 48 h.

- 29-12-2026: publicados 8 vídeos (más la prueba privada), todos a su hora. Datos de Buffer del 28-12 a las 7:47: los cuatro primeros Shorts, entre 1.016 y 1.412 visitas; el largo «Alguien alquila», 16 visitas en unas 12 horas. Los del día 28 aún salen a cero. Uno de los comentarios de cada vídeo es el nuestro. Suscriptores según Metricool: 9 (día 27), 13 (28), 23 (29). Menos de 10 vídeos: sin conclusiones.
- 29-12-2026: esta tarea sigue sin navegador en la nube y no puede abrir YouTube. Si el 31 pasa lo mismo, no se podrán contar los votos de «Los pasos» y «El cartel»: las partes 2 salen sin decir que ganó ninguna. La búsqueda de ideas parecidas se hizo con el buscador web, que apenas enseña Shorts.
- Las voces: una frase muy corta por altavoz no se entiende si el timbre suena a la vez; dejar medio segundo entre los dos.

- 29-12-2026 (búsqueda en YouTube, filtro Shorts, en español): de 105 Shorts de «qué hacer si…», 34 pasan de 10.000 visitas; de 84 de terror inventado con los ganchos de siempre, 3. Las ideas que se le ocurren a cualquiera (mirilla, tu propio número, robot aspirador, 3:33) tienen decenas de copias con unas 1.000-1.500 visitas, que es lo que hacemos nosotros. Cambio: la mitad de los Shorts nuevos, «¿qué haces si…?», contados como una historia y con giro final. Es una pista, no una garantía: YouTube ordena la búsqueda a su manera.
- 29-12-2026: YouTube Studio sí funciona con este canal. «No tienes permiso» salía por entrar con la dirección directa y otra cuenta activa: hay que cambiar de cuenta en el menú del avatar. Las tres están abiertas en el navegador de la aplicación.
- 29-12-2026: los comentarios y las visitas de cada Short se pueden mirar en Studio (Contenido > Shorts) y en la página del vídeo desde ese navegador; en la nube, no.
- Al buscar en YouTube con el navegador de la aplicación, la segunda página seguida a veces no carga: abrir una búsqueda y pedir las demás con `fetch('/results?search_query=…&sp=EgIQCQ%253D%253D')`, de dos en dos.
- La voz dice bien «gruñéndole» y mal «le gruñe» (se entiende «gruña»): cambiar la frase.

## 29-12-2026, tarde: cosas prácticas
- **YouTube limita las miniaturas propias por día** mientras el canal no tenga «Funciones avanzadas»: el 29-12 entraron dos y las otras dos no («Verificación única obligatoria»). El 31-12 entraron nueve seguidas y ya la tienen todos los programados hasta el 4-1-2027. Se ponen en `https://studio.youtube.com/video/<ID>/edit`. En un Short importa poco: casi nadie la ve.
- Cada tanda de pasos en el navegador del ordenador tiene unos 50 segundos: separar en bajar y meter el archivo, rellenar los datos y programar.
- Lo que más se ve ahora de nuestro tema: «qué hacer si te siguen por la calle» (media de 81.000 visitas en el último mes). `los-mismos-pasos` va de eso y sale el 3-1 a las 3:10: mirar sus cifras las primeras.

- 30-12-2026: Metricool falló por un límite nuevo (4 vídeos de YouTube al mes en el plan gratis). Se pasaron nueve vídeos a YouTube Studio en 10 minutos. Al programar: esperar 2 segundos antes de pulsar el día en el calendario; si no, no coge la fecha. Las miniaturas propias tienen límite diario: ese día se puso solo la del largo. Pendientes, sin prisa: los Shorts del 31-12 al 2-1, los-mismos-pasos y la-voz-de-tu-madre.

- 31-12-2026: comprobado en Buffer que «Los pasos 1» salió a las 3:10 (primer Short a esa hora, por YouTube Studio); aún sin cifras. Datos de Buffer del 30-12 a las 19:29: los Shorts, entre 1.190 y 1.818 visitas; los dos con más, `ruido-en-casa` (¿qué haces si…?, 1.818 y 30 me gusta) y `armario-japon` (caso real, 1.719 y 36 me gusta, en solo un día). `la-nota-de-voz`, 6 comentarios. El largo, 58. Suscriptores según Metricool: 39 (día 30) y 41 (31). Al leer, solo seis Shorts tenían 48 h: sin conclusiones. Ojo al comparar: los dos primeros salieron a las 17:40, así que no se sabe si es el tema o la hora.
- 31-12-2026: huecos cubiertos hasta el 4-1-2027 a las 21:10 según el registro; no se han hecho vídeos de más. Primer hueco libre: 5-1-2027 a las 3:10. Desde la nube no se puede abrir YouTube: los votos de «Los pasos» (desde el 1-1) y de «El cartel» (desde el 3-1) solo se pueden contar con el navegador del ordenador de Artur. Sin ese recuento, `votos` se queda en null y no hay segunda parte.
