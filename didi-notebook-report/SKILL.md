---
name: didi-notebook-report
description: Úsalo cuando pidan un reporte con toques a mano, estilo cuaderno o "hecho a mano" con la marca DiDi. Genera una página HTML de reporte sobre fondo blanco con logo de DiDi, paleta oficial y anotaciones, subrayados y círculos manuscritos en naranja. También exporta a PNG con Playwright.
version: '2.0.0'
---

# Reporte con toques a mano (marca DiDi)

Versión 2.0 (diciembre de 2026): base blanca con la marca DiDi en lugar del papel crema, anotaciones a mano solo donde cumplen contraste, todo en español y plantilla aprobada en el Taller DiDi Builders.

La idea: un reporte limpio y de marca, con pocos toques manuscritos que dirigen la atención (una anotación, un círculo sobre la cifra clave, un subrayado). Lo manuscrito es acento, nunca el texto principal.

## Archivos del skill

- `templates/reporte-template.html`: reporte aprobado (campañas de adquisición en Colombia). Copia su estructura y su CSS; cambia solo el contenido.
- `assets/didi-logo.png`: logo positivo de DiDi (fondo transparente). Cópialo junto al HTML.

## Proceso

1. Reúne los datos y verifícalos antes de escribir: cada cifra del reporte debe salir de una fuente o de un cálculo que hiciste. Si recalculas y algo no cuadra con lo que te dieron, corrígelo y avísalo.
2. Arma la historia en 3 a 5 secciones numeradas, cada una con un título que dice el hallazgo.
3. Escribe el HTML a partir de la plantilla.
4. Revisa en el navegador (o con captura) que las anotaciones no se monten sobre otros textos.
5. Publica como artifact si la sesión lo permite; si piden imagen, exporta PNG.

## Marca DiDi (resumen de la guía `marca-didi`)

Si el skill `marca-didi` está instalado, léelo. Reglas mínimas:

```css
:root {
  --orange: #FC4C02;   /* acento: cifras grandes, barras, anotaciones grandes, bordes sobre blanco */
  --gray: #3C2F38;     /* títulos, texto, tablas, botones oscuros */
  --white: #FFFFFF;    /* fondo de la página y de tarjetas */
  --warm: #F5EDEB;     /* bloques de apoyo (solo con texto gris) */
  --peach: #FFDCD2;    /* etiquetas suaves (solo con texto gris) */
  --neutral: #E9E8E9;  /* fondo exterior y separadores */
  --blue: #0056EF;     /* serie secundaria o comparativa */
  --muted: #6E626B;    /* texto secundario (5,8:1 sobre blanco) */
}
```

- Tipografía del texto: `'Didi Sans', Arial, Helvetica, sans-serif` (DiDi Sans requiere licencia; Arial es el respaldo).
- Toques a mano: `Caveat` de Google Fonts, peso 500–700.
- **Contraste:** el naranja `#FC4C02` sobre blanco da 3,4:1. Solo sirve para texto grande (24 px o más, o 19 px en negrita), cifras, barras y bordes. Nunca en texto normal y nunca sobre `#F5EDEB`, `#E9E8E9` ni `#FFDCD2`. Sobre esos fondos, las anotaciones van en `#3C2F38` o `#0056EF`.
- **Logo:** usa el archivo real (`assets/didi-logo.png`), versión positiva, solo sobre fondo claro. No lo recolorees, no lo redibujes y no escribas "DiDi" con una fuente para simularlo. No hay versión blanca en el skill: no pongas el logo sobre naranja.
- Escribe siempre `DiDi`, nunca `Didi` ni `DIDI`.
- Esquinas de 4 a 8 px; etiquetas y botones en píldora (`border-radius: 9999px`).

## Componentes

Todos están en la plantilla con su CSS.

1. **Cabecera:** logo a la izquierda (alto 40 px) y crédito a la derecha ("Taller DiDi Builders · Marketing CoE / Preparado por Muno Labs" o el que corresponda).
2. **Título y bajada:** H1 de 40 px en `#3C2F38`, bajada en gris secundario, etiqueta en píldora con el periodo y una anotación manuscrita corta (por ejemplo, "ojo: datos sintéticos").
3. **Secciones numeradas:** H2 de 28 px con el número en naranja.
4. **Tarjetas comparativas:** borde de 2 px `#3C2F38`, radio 8 px, cifra de 48 px. La cifra del caso a revisar va en naranja, con un círculo dibujado a mano (SVG con trazo naranja) encima.
5. **Barra dividida:** compara dos valores (gris `#3C2F38` contra naranja), con una píldora oscura "Gana …".
6. **Barras horizontales:** fondo blanco, el caso a revisar en naranja, el grupo de referencia en gris, los demás en azul; un escenario hipotético con rayado naranja.
7. **Tablas:** cabecera oscura `#3C2F38` con texto blanco, filas con líneas `#E9E8E9`, fila de total en `#F5EDEB`, fechas en etiqueta `#F5EDEB`.
8. **Etiquetas de lectura:** píldora con borde naranja de 2 px y texto gris (por ejemplo, "↓ falla de medición"). La flecha o el texto dicen el estado: el color nunca lo dice solo.
9. **Bloque de conclusiones:** fondo `#F5EDEB`, títulos en negrita gris.
10. **Bloque de recomendaciones:** blanco con borde gris de 2 px.
11. **Pie:** crédito, aclaración de datos y una firma manuscrita en gris.

### Toques a mano

```html
<!-- Anotación: Caveat, naranja, 24 px o más, rotada -->
<span class="hand tilt">mejor CTR… y casi nadie viaja</span>

<!-- Círculo sobre una cifra -->
<span class="circ">13,1%<svg viewBox="0 0 120 60" preserveAspectRatio="none" aria-hidden="true">
  <path d="M8 32 C 6 10, 70 2, 108 14 C 122 22, 110 52, 62 55 C 22 57, 2 44, 12 22"
        fill="none" stroke="#FC4C02" stroke-width="2.5" stroke-linecap="round"/></svg></span>

<!-- Subrayado bajo una cifra -->
<span class="ul">93<svg viewBox="0 0 100 14" preserveAspectRatio="none" aria-hidden="true">
  <path d="M2 9 C 25 3, 55 13, 98 5" fill="none" stroke="#FC4C02" stroke-width="3" stroke-linecap="round"/></svg></span>
```

Usa de 3 a 6 toques en todo el reporte. Varía la rotación (−2° a 1,5°). Deja margen vertical entre dos anotaciones seguidas: rotadas se montan.

## Estructura recomendada

1. Cabecera, título, bajada y periodo
2. La comparación principal (tarjetas y barras divididas)
3. El detalle caso a caso (barras horizontales con anotaciones)
4. Alertas o calidad de datos (tablas)
5. Voz del usuario o hallazgo cualitativo (tarjeta con cifra)
6. Conclusiones y recomendaciones
7. Pie con fuentes y aclaraciones

## Exportar a PNG

Google Fonts no siempre carga en el entorno de trabajo. Baja las fuentes con npm (`npm pack @fontsource/caveat`) e inyéctalas al capturar:

```python
from playwright.sync_api import sync_playwright
import pathlib
F = pathlib.Path('fuentes')  # caveat-latin-400/500/700-normal.woff2 de @fontsource/caveat
css = "\n".join(f"@font-face{{font-family:'Caveat';font-weight:{w};src:url('file://{F.resolve()}/caveat-latin-{w}-normal.woff2')}}" for w in (400, 700))
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 1100, 'height': 900}, device_scale_factor=2)
    pg.route("**/fonts.g*/**", lambda r: r.abort())
    pg.goto(f'file://{pathlib.Path(html_path).resolve()}')
    pg.add_style_tag(content=css)
    pg.wait_for_timeout(1500)
    pg.query_selector('.page').screenshot(path=png_path)
    b.close()
```

## Lista de chequeo

- [ ] Cada cifra tiene fuente o cálculo verificado
- [ ] Logo real, positivo, sobre blanco, sin recolorear
- [ ] Ningún texto normal en naranja; ningún naranja sobre `#F5EDEB`, `#E9E8E9` o `#FFDCD2`
- [ ] Anotaciones a mano de 24 px o más y sin montarse sobre otros textos
- [ ] El estado de una fila o tarjeta se dice con palabras o flechas, no solo con color
- [ ] Se lee bien a 400 px de ancho
- [ ] HTML autocontenido (CSS en línea, fuentes por Google Fonts, imágenes junto al archivo)
