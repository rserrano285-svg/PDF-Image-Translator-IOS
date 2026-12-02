# Changelog — PDF Image Translator IOS

Convención RS App: cada versión vive en su carpeta (`V1`, `V2`, …) y se registra aquí.

## Mejora — Idioma de origen y contexto de frase (2026-12-02)

- `ocr-langs.js` respeta el idioma de origen elegido en la PWA (antes el adaptador usaba inglés fijo); en automático usa `eng,spa`.
- El motor compartido trae la traducción por párrafo completo con contexto (`image-engine-v14.js`).
- Prueba enfocada con `node:test` para `ocrLangs` (2/2 en verde).

## Corrección — Limpieza del OCR solo en iOS (2026-12-01)

- El adaptador de la PWA quita la «J» suelta al final de «LOS ÁNGELES J» y el «LL» ruidoso delante de «compton», sin tocar Windows ni el motor compartido.
- Registro `[traductor] iOS palabras` en consola para ver qué leyó el OCR de la tercera línea del título.

## Corrección — Carga forzada del motor (2026-12-01)

- El motor se sirve como `image-engine-v13.js` (nombre con versión) para que el service worker no reutilice la caché del archivo anterior.
- De ahora en adelante cada cambio del motor lleva sufijo nuevo.

## Corrección — Etiquetas de mapa y contraste (2026-11-30)

- Mismo fix que Windows: la etapa 2 descarta etiquetas cortas de mapa en minúsculas y el título usa blanco sobre fondo oscuro para que se lea.

## Corrección — OCR en inglés para el motor compartido (2026-11-30)

- El adaptador de OCR usa solo inglés, igual que Windows, para que la confianza y la detección de “modo mapa” coincidan.
- Así los nombres de ciudades (`Gardena`, `Lynwood`, `Paramount`) se dejan sin traducir como en Windows.

## Corrección — Agrupación por solapamiento vertical (2026-11-30)

- Mismo fix que Windows: agrupación de palabras por solapamiento vertical, «119» separado del resto, números sueltos aceptados con menos confianza y registro `[traductor] párrafos (etapa 1)`.

## Corrección — Agrupar líneas por tamaño similar (2026-11-30)

- Una palabra solo se une a una línea si su tamaño es parecido: evita que una cifra grande («119») mezcle en una sola línea texto de otros tamaños.
- Los huecos entre palabras se miden con la altura típica, no con la mayor.
- Líneas de tamaños muy distintos ya no se unen en el mismo párrafo: cada una conserva su tamaño y color.
- Registro `[traductor] párrafos` en consola para depurar el OCR.

## Corrección — Mismo motor de imagen que Windows (2026-11-29)

- La PWA usa el mismo `image-translate.ts` de Windows, empaquetado como `image-engine.js`, con adaptadores para el OCR y el traductor de iOS.
- Por fin comparte exactamente las correcciones del título: frase completa, línea vecina, corrección «la liga está amañada» y topes para no borrar la foto.
- El service worker incluye el nuevo archivo (caché `v8-v8`).

## Mejora — Modo oscuro por defecto (2026-11-29)

- La app abre en **modo oscuro**; el botón de la cabecera cambia a claro y la preferencia se guarda en `localStorage`.
- Colores de tema y barra de estado del iPhone actualizados al oscuro.

## Corrección — Título completo y «la liga está amañada» (2026-11-29)

- Igual que Windows: se ignoran manchas grandes de la foto, se usa la altura mediana de las palabras y se rechazan bloques gigantes.
- Si el título está en mayúsculas, se busca la línea vecina con OCR de región ampliada y binarizada (alcance máximo 160 px, mismo tamaño de letra).
- Las correcciones de español se aplican a la frase completa y se redistribuyen entre los segmentos de color: «amparado» → «amañado», concordancia con «liga» y «es amañado» → «está amañada».
- Sobre foto se rellena interpolando los cuatro bordes en vez de borrar con blanco.

## Corrección — Auditoría de traducción de imágenes (2026-11-28)

- Filtro de OCR: confianza ≥ 65, altura ≥ 10 px y al menos 2 letras.
- Agrupación en **párrafos** para traducir texto completo y volver a acomodarlo.
- Dos pasadas: primero tapar todas las cajas (margen de 3 px) y después dibujar los textos.
- Color de fondo por **mediana de anillo** alrededor del párrafo.
- Búsqueda **binaria** del tamaño de fuente con `measureText`.
- Reintento de OCR a 2x cuando el primer paso no detecta palabras.

## Mejora — Nombre incremental al guardar (2026-11-28)

- Al guardar se sugiere el nombre original con número: `nombre1.pdf`, `nombre2.png`, etc.
- El contador por nombre base se guarda en `localStorage`.

## Corrección — Texto sobre foto (2026-11-28)

- Si el fondo de una línea no es liso (foto, degradado), se deja el texto original: antes se estiraba una franja con texto y salían manchones.
- Las líneas sobre fondo liso se rellenan con el color del borde limpio y se dibujan en una sola línea, sin solapes.

## Mejora — Fondos con foto (2026-11-28)

- El borrado del texto original ya no pinta un color sólido: estira una franja limpia de la zona, así se conservan mejor las fotos y los fondos claros.
- Límite de altura más estricto y truncado con «…» para que las líneas traducidas no se pisen.
- Umbral de color más alto para no dividir una línea en segmentos por antialias.

## V8 — Colores y formato conservados en imágenes (2026-11-27)

- **Imágenes**: el OCR trabaja por palabra y detecta el color de la tinta de cada una, por lo que las etiquetas coloreadas (p. ej. rojas sobre fondo negro) conservan su color en la traducción.
- La línea se divide en tramos de igual color y cada tramo se traduce y se dibuja con su color original.
- El fondo se toma del **color dominante de la zona**, así se respetan fondos negros, claros y banners de color (no aparecen rectángulos grises).
- La fuente se reduce hasta que la traducción cabe en el **ancho y la altura disponibles** hasta la siguiente línea: el texto ya no se pisa entre líneas.
- Service worker con caché `pdf-translator-v8-v1`; la raíz y el `404.html` apuntan a V8. V7 se conserva como respaldo.
- Sin cambios en la traducción de PDFs con capa de texto ni en el diseño Cristal Claro.

## V7 — Cristal claro (2026-11-27)

- Diseño **Cristal Claro**: fondo claro con degradados azules, tarjetas translúcidas y acentos azules, basado en el mockup `pdf-mockup.html`.
- El **modo claro es el predeterminado**; el botón de la cabecera alterna a cristal oscuro.
- Insignia `V7` en la cabecera, pie de página e iconos/manifiesto propios (`*-v7.png`).
- Service worker con caché `pdf-translator-v7-v1`; limpia las cachés de V6 y anteriores.
- La raíz y el `404.html` redirigen a V7. V6 se conserva como respaldo.
- Sin cambios en el motor de traducción, OCR ni generación de PDF/imagen.

## V6 — Respaldo de traducción y error visible (revisión 14)

- Portado el renderizado de la app de Windows, respaldos de traducción y mensaje de error visible.
