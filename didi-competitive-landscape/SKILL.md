---
name: didi-competitive-landscape
description: Genera análisis de competencia en HTML con la marca DiDi, logos de los competidores y gráficos Chart.js. Usa cinco fuerzas de Porter, océano azul, mapa de posicionamiento y radar de competitividad. Úsalo para análisis de competidores, posicionamiento de mercado y evaluación de ventajas competitivas.
version: '3.0.0'
---

# Análisis de competencia con la marca DiDi

Versión 3.0 (diciembre de 2026): estilo de marca DiDi en lugar del estilo Apple, logos de los competidores de movilidad incluidos, todo en español y lecciones del análisis de movilidad en Colombia hecho para el Taller DiDi Builders.

## Archivos del skill

- `templates/reporte-competencia.html`: informe aprobado (movilidad por app en Colombia). Copia su estructura, CSS y configuración de Chart.js.
- `assets/logos/`: `didi-logo.png`, `logo-indrive.png`, `logo-uber.png`, `logo-yango.png`, `logo-cabify.png` (PNG con fondo transparente, versión para fondo claro). Copia los que uses junto al HTML.

## Proceso

```
1. Definir el análisis → competidores, industria, objetivo
2. Buscar datos       → búsquedas web con cifras reales y fechas
3. Aplicar marcos     → 2 o 3 marcos según el objetivo
4. Armar el informe   → HTML con la marca DiDi y gráficos Chart.js
5. Revisar y publicar → captura o vista previa, luego artifact
```

## Paso 1: definir el análisis

Confirma (o deduce si ya está claro):

- **¿Qué competidores?** De 2 a 5
- **¿Qué industria o categoría y qué país?**
- **¿Para qué?** Decisión de inversión, entrada a un mercado, posicionamiento de producto o contenido para un taller

## Paso 2: buscar datos

**Busca en la web; nunca inventes cifras.** Como mínimo:

```
"[marca A] [marca B] participación de mercado [país] [año]"
"[categoría] [país] usuarios activos [año]"          (Sensor Tower, data.ai)
"[marca] [país] usuarios conductores ciudades [año]"  (comunicados, entrevistas)
"[categoría] regulación [país] [año]"                 (si es un sector regulado)
```

Datos a reunir:

- Participación de mercado, usuarios activos, descargas o ingresos
- Cobertura (ciudades, municipios)
- Modelo de precio y productos
- Fechas de llegada al país
- Movimientos recientes y regulación

**Reglas de datos:**

- Cada cifra con fuente y fecha al final del informe.
- **Las cifras de cada empresa no suelen ser comparables:** unas son usuarios activos, otras acumulados y otras nuevos. Escríbelo debajo de la tabla.
- La participación por usuarios activos es un indicador aproximado: un usuario puede tener varias apps y no mide viajes ni ingresos. Dilo junto al gráfico.
- Lo que no tenga dato público se escribe "Sin dato verificado", no se estima en silencio.
- Puntajes de radar, cinco fuerzas y mapa de posicionamiento son estimaciones del analista: márcalos así y explica cómo se puntuó.

## Paso 3: marcos de análisis

Escoge 2 o 3 según el objetivo.

### Cinco fuerzas de Porter (atractivo de la industria)

| Fuerza | Qué evaluar | Puntaje 1–5 |
| --- | --- | --- |
| Amenaza de nuevos entrantes | Capital necesario, lealtad de marca, economías de escala, regulación | |
| Poder de los proveedores (en plataformas: los conductores) | Concentración, si trabajan para varias apps | |
| Poder de los compradores | Costo de cambiar, sensibilidad al precio, medio de pago | |
| Amenaza de sustitutos | Taxi en la calle, transporte público, moto propia | |
| Rivalidad | Número de competidores, descuentos, diferenciación | |

En sectores regulados agrega la regulación como "sexta fuerza" en un bloque aparte.

### Mapa de posicionamiento

Dos ejes que importen al objetivo (por ejemplo: precio fijado por la app contra precio negociado; solo movilidad contra super app). Tamaño de la burbuja = usuarios activos o ingresos. Si un competidor no tiene dato comparable, usa tamaño fijo y dilo.

### Océano azul (eliminar, reducir, incrementar, crear)

Para la empresa protagonista (normalmente DiDi). Preséntalo como hipótesis para discutir, no como recomendación.

### Radar de competitividad

6 a 8 dimensiones, puntaje 0–100 por competidor, con una tabla corta de cómo se puntuó cada dimensión.

## Paso 4: informe HTML con la marca DiDi

### Marca DiDi (resumen de la guía `marca-didi`)

Si el skill `marca-didi` está instalado, léelo. Reglas mínimas:

```css
:root {
  --bg: #FFFFFF; --card: #FFFFFF; --warm: #F5EDEB;
  --text: #3C2F38; --muted: #6E626B; --line: #E9E8E9;
  --accent: #FC4C02;
  /* un color fijo por competidor, todos con 3:1 o más sobre blanco */
  --didi: #FC4C02; --indrive: #3AA537; --uber: #3C2F38; --yango: #0056EF; --cabify: #9A8F96;
}
body { font: 17px/1.65 'Didi Sans', Arial, Helvetica, sans-serif; font-variant-numeric: tabular-nums; }
```

- **Gráficos siempre sobre fondo blanco** (los acentos solo cumplen 3:1 sobre blanco). Tarjetas blancas con borde `#E9E8E9` de 2 px y radio de 8 px.
- La tarjeta de DiDi puede ir en `#F5EDEB` para destacarla, pero entonces nada naranja dentro: puntos, textos y cifras en gris.
- Naranja `#FC4C02` solo para DiDi en los gráficos, cifras grandes y bordes sobre blanco. Nunca texto normal en naranja.
- Para un competidor sin color asignado usa `#0056EF`, `#3C2F38` o `#9A8F96`. Nunca amarillo `#FFB300` en barras o líneas sobre blanco.
- **Logos:** usa los archivos reales de `assets/logos/`, sin recolorearlos ni redibujarlos, y solo sobre fondo claro. Alturas: 28 px en tarjetas, 22 px en tablas, 24 px en listas. Escribe el nombre en el `alt`. Si un competidor no tiene logo en la carpeta, escribe su nombre como texto (no imites su logo).
- Cabecera con el logo de DiDi a la izquierda (40 px de alto) y el crédito a la derecha ("Taller DiDi Builders · Preparado por Muno Labs" o el que corresponda).
- Los logos de terceros se usan solo para identificar a cada empresa en el análisis comparativo.
- Escribe `DiDi`, nunca `Didi` ni `DIDI`.

### Chart.js

```html
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js"></script>
```

```javascript
Chart.defaults.color = '#6E626B';
Chart.defaults.borderColor = '#E9E8E9';
Chart.defaults.font.family = "'Didi Sans', Arial, Helvetica, sans-serif";
const C = {didi:'#FC4C02', indrive:'#3AA537', uber:'#3C2F38', yango:'#0056EF', cabify:'#9A8F96'};

// Opciones comunes
{
  responsive: true, maintainAspectRatio: false,
  plugins: {
    legend: { position: 'bottom', labels: { usePointStyle: true, padding: 20, font: { size: 13 } } },
    title: { display: true, font: { size: 17, weight: '600' }, color: '#3C2F38', padding: { bottom: 20 } }
  }
}
// Barras: borderRadius 4, sin borde. Anillo: cutout '55%', borderWidth 0.
// Radar: relleno con transparencia 0,08–0,10, línea de 2 px. Burbujas: transparencia 0,5, borde 1,5 px.
// Cuadrícula: '#E9E8E9'. Barras de contexto: '#9A8F96' y '#3C2F38'; serie principal: '#FC4C02'.
```

Cada gráfico va en una caja con altura fija (`height: 340px` o `420px`) para que Chart.js no crezca sin control.

### Gráficos recomendados (según los datos disponibles)

1. **Participación o usuarios activos:** anillo o barras horizontales
2. **Evolución o comparación de métricas:** barras agrupadas
3. **Radar de competitividad:** 6 a 8 dimensiones, una línea por competidor
4. **Mapa de posicionamiento:** burbujas
5. **Cinco fuerzas:** radar con una tabla al lado

Cinco o seis gráficos bastan; cada uno debe decir algo.

### Estructura del informe

```
1. Cabecera con logo y crédito
2. Título que dice el hallazgo + bajada con alcance y fecha + línea de fuentes
3. Tarjetas de cifra clave (una por competidor, con su logo)
4. Estructura del mercado (gráficos + un párrafo de lectura)
5. Perfil de cada jugador (tabla con logos y aclaración de comparabilidad)
6. Posicionamiento (mapa de burbujas)
7. Competitividad comparada (radar + cómo se puntuó)
8. Cinco fuerzas (+ regulación si aplica)
9. Océano azul para la empresa protagonista (hipótesis)
10. Una línea por competidor y 2–3 hallazgos
11. Fuentes (letra pequeña al final)
```

### Tablas

```css
table { width: 100%; border-collapse: collapse; font-size: 15px; }
th { text-align: left; padding: 12px 16px; border-bottom: 2px solid #3C2F38; font-weight: 600; font-size: 13px; color: #6E626B; }
td { padding: 14px 16px; border-bottom: 1px solid #E9E8E9; vertical-align: top; }
/* sin líneas verticales ni borde exterior; en pantallas angostas, la tabla va en un contenedor con overflow-x: auto */
```

## Paso 5: revisar y publicar

1. Escribe el HTML en un archivo con los logos al lado.
2. Revísalo en ancho completo y a 400 px (captura con Playwright o vista previa): logos visibles, gráficos sin cortes, tablas legibles.
3. Publícalo como artifact con los PNG de los logos.
4. Pregunta si quieren ajustes.

## Notas

- **Datos primero:** dato real con fuente; si no hay, "estimación" explícita.
- **Juicio sobrio:** el análisis es objetivo; las conclusiones son hallazgos y las propuestas son hipótesis.
- **Menos es más:** 5 o 6 gráficos con contenido.
- **Responsive:** `max-width: 980px` y reglas para pantallas angostas.
