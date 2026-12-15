---
name: didi-board
description: Úsalo cuando entreguen un guion hablado (para video, clase o charla) y quieran convertirlo en láminas con dibujos a mano y la marca DiDi para grabar pantalla o presentar. Se activa con "haz el board", "pasa este guion a láminas", "/board", "láminas para grabar" o cuando peguen un guion y pidan apoyo visual.
version: '2.0.0'
---

# Guion → láminas con dibujos a mano (marca DiDi)

Versión 2.0 (diciembre de 2026): la salida por defecto es un **deck editable** (tipo Slides) con la marca DiDi, dibujos a mano en la paleta oficial y notas del orador con el guion. Todo en español. El HTML suelto queda solo como respaldo.

## Archivos del skill

- `templates/deck.json`, `templates/deck.css` y `templates/slides/*.html`: deck aprobado de 6 láminas (apertura de la sección de datos del Taller DiDi Builders). Copia el CSS tal cual y usa las láminas como patrones de diseño.
- `assets/didi-logo.png`: logo positivo de DiDi (fondo transparente).
- `board-template.html`: respaldo en un solo archivo HTML, con navegación, para cuando no se pueda crear un deck editable.

## Entrada

Un guion hablado en español (normalmente de 300 a 2.000 palabras). Si no hay guion pero sí material, escribe uno corto y muéstralo antes o entrégalo junto al deck.

## Proceso

1. **Divide el guion en 5 a 8 bloques**, una lámina cada uno:
   - Una sola idea por lámina
   - La pregunta o el gancho inicial va sola
   - Las comparaciones van solas
   - La frase de cierre va sola, en la lámina de acento naranja
   - Nunca más de 8 láminas
2. **Escoge el tipo visual de cada bloque:**

| Contenido del guion | Patrón | Lámina de ejemplo |
| --- | --- | --- |
| Pregunta o gancho con 2–3 puntos | Puntos numerados + dibujo a la derecha | `pregunta.html` |
| Lista de problemas o cifras | Rejilla 2×2 de tarjetas con cifra grande | `data-cruda.html` |
| Proceso o pasos | Cajas con flechas + dibujo a la derecha | `orden.html` |
| A contra B | Tabla de dos columnas con cabecera oscura | `formato.html` |
| Algo que cambia en el tiempo | Puntos + gráfico dibujado a mano | `caida.html` |
| Frase de cierre | Lámina naranja con titular blanco y panel blanco | `regla.html` |

3. **Crea el deck editable.** Si la sesión tiene el tipo de artifact Slides, crea el deck desde ese tipo, sube `assets/didi-logo.png` como recurso y reemplaza en las láminas `/_blob/...` por la dirección que te devuelva la subida. Copia `templates/deck.css`, arma `deck.json` (título, orden, secciones, `faces` con Caveat) y escribe las láminas siguiendo las instrucciones del tipo.
4. **Pon el guion en las notas del orador** (`<aside>` al final de cada lámina), con el fragmento que corresponde a esa lámina.
5. **Revisa el resultado** mirando las láminas: textos que se montan, dibujos cortados, letras manuscritas que no cargaron.
6. Si no se puede crear un deck editable, usa `board-template.html`: cambia `{{TITLE}}`, `{{TOTAL}}` y reemplaza `<!-- AQUÍ VAN LAS LÁMINAS -->`.

## Marca DiDi (resumen de la guía `marca-didi`)

Si el skill `marca-didi` está instalado, léelo. Reglas mínimas:

- Fondo de contenido `#FFFFFF`; una lámina de apoyo en `#F5EDEB`; la lámina de cierre en `#FC4C02`.
- Texto y títulos `#3C2F38`; texto secundario `#6E626B`; acento naranja `#FC4C02`; secundario azul `#0056EF`; etiquetas en `#FFDCD2` con texto gris.
- Tipografía: `'Didi Sans', Arial, sans-serif` para todo el texto; `Caveat` (Google Fonts) solo para anotaciones y rótulos de los dibujos.
- **Contraste:** naranja sobre blanco solo en texto grande (titulares, cifras, anotaciones de 40 px o más en el lienzo de 1920×1080). Sobre `#F5EDEB` nada naranja: usa azul `#0056EF` o gris. Sobre la lámina naranja, solo titulares grandes en blanco; el resto va en un panel blanco con texto gris.
- **Logo:** archivo real, versión positiva, solo sobre fondo claro: en el pie de cada lámina blanca (77×24 px) y dentro del panel blanco en la lámina naranja. Nunca sobre naranja, nunca recoloreado ni redibujado.
- Escribe `DiDi`, nunca `Didi` ni `DIDI`.

## Escala tipográfica (lienzo de 1920×1080)

| Uso | Tamaño | Peso |
| --- | --- | --- |
| Titular de la lámina de cierre | 96 px | 700 |
| Título de lámina | 64 px | 700 |
| Cifra en tarjeta | 96 px | 700 |
| Texto de puntos | 36 px | 400 |
| Texto de apoyo | 32 px | 400 |
| Anotación a mano (Caveat) | 40–48 px | 500–700 |
| Etiqueta, pie, aclaraciones | 24 px | 400–700 |

## Dibujos a mano

- **Trazos en SVG, textos en HTML.** Dentro de un `<svg>` en el editor de láminas las fuentes web no cargan y Caveat sale en otra letra. Dibuja solo líneas y formas en el SVG, y pon cada rótulo como un `<p class="lab">` con posición absoluta encima (la clase `.lab` está en `deck.css`). Mira `pregunta.html`, `orden.html` y `caida.html`.
- Líneas con curvas un poco irregulares (`C` en el path), extremos redondeados, grosor de 4 a 7 px.
- Colores: naranja para lo que hay que mirar, gris para la estructura, azul para lo que "se ve bien" o es secundario.
- Flechas y conexiones con línea punteada (`stroke-dasharray="10 8"`).
- Tamaño del dibujo: unos 460–560 px de ancho y 560–600 px de alto.
- Cada `<svg>` lleva `aria-label` con lo que muestra.
- Sin emojis: sale una fuente de sistema que no combina.

## Lista de chequeo

- [ ] Entre 5 y 8 láminas, una idea por lámina
- [ ] Títulos cortos y con la misma gramática en todas
- [ ] Cada dibujo se relaciona con el contenido, no es adorno
- [ ] La frase clave del guion va en la lámina de cierre o en un recuadro con borde
- [ ] Guion en las notas del orador
- [ ] Logo real en el pie de las láminas claras; ninguno sobre naranja
- [ ] Ningún texto pequeño en naranja; nada naranja sobre `#F5EDEB`
- [ ] Revisado visualmente: nada montado ni cortado
