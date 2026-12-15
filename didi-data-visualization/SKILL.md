---
name: didi-data-visualization
description: Crea visualizaciones de datos con la marca DiDi. Por defecto entrega un dashboard interactivo (artifact de tipo Data con d3) y, si piden imagen, gráficos en Python (matplotlib, seaborn, plotly). Úsalo para escoger el tipo de gráfico, armar dashboards, figuras para reportes o presentaciones y aplicar principios de diseño, accesibilidad y color.
user-invocable: false
version: '2.0.0'
---

# Visualización de datos con la marca DiDi

Versión 2.0 (diciembre de 2026): salida por defecto en dashboard interactivo en lugar de PNG, paleta DiDi, plantilla aprobada en el Taller DiDi Builders, script para probar la página antes de publicarla y todo en español.

## Archivos del skill

- `templates/dashboard-index.html`: página aprobada de un dashboard (campañas de pasajeros): KPIs, mapa de calor, dispersión, series diarias y barras, con calcs, marcas, dibujos y tooltips. Úsala como base.
- `scripts/probar_dashboard.py`: simula la capa de datos con tus CSV, dibuja la página en Chromium y guarda capturas a 1200 y 420 px. Úsalo antes de guardar.
- `scripts/graficos_png.py`: respaldo en imagen (4 gráficos + tarjeta de hallazgos en un PNG) con la paleta DiDi.
- `assets/didi-logo.png`: logo positivo de DiDi para la cabecera.

## Qué entregar

1. **Por defecto: un dashboard interactivo.** Si la sesión ofrece el tipo de artifact **Data**, crea el dashboard desde ese tipo y sigue sus instrucciones (datasets, `files/index.html`, `dash.calc`, `dash.draw`, marcas `data-source` y `data-field`). Parte de `templates/dashboard-index.html`.
2. **Si no hay tipo Data:** una página HTML autocontenida con d3 o Chart.js desde un CDN, con los datos incrustados como JSON, publicada como artifact.
3. **Solo si piden una imagen** (para pegar en un chat, en un documento o en una lámina): PNG con `scripts/graficos_png.py` o con los patrones de Python de abajo.

## Proceso para el dashboard

1. **Explora los datos** con Python: columnas, tipos, vacíos, rangos. Calcula las cifras clave a mano para tenerlas como referencia.
2. **Sube los archivos** (CSV) y el logo como recursos del artifact. Cada CSV es un dataset `datasets/<id>` de tipo archivo, con `title`, `description`, `updated` y `fixed: true` si no hay fuente viva. Avisa que cualquiera que abra el dashboard puede leer esos archivos completos.
3. **Escribe las calcs** (`dash.calc`): cada número que muestra la página sale de un dataset o de una calc, nunca de un script suelto. Los valores de un CSV llegan como texto: conviértelos con `+v` y trata `''` y `null` como vacío.
4. **Escribe la página** siguiendo la regla de un solo escritor: el texto fijo va en el HTML; lo que depende de los datos va en elementos `data-draw` vacíos (con `—`), que se llenan con `dash.draw`. Marca cada cifra con `data-source`, `data-field` y `data-row` o `data-where`.
5. **Pruébala localmente:**
   ```
   python3 scripts/probar_dashboard.py pagina.html campanas=campanas.csv comentarios=comentarios.csv \
       --logo /_blob/<id-del-logo>=assets/didi-logo.png --calc kpi
   ```
   Revisa las capturas a 1200 y 420 px y compara las cifras de `--calc` con tus cálculos de referencia.
6. **Guarda** con un solo lote (`dash/meta` con `lang: "es-CO"`, los datasets y `files/index.html`). Para cambios pequeños después, reemplaza fragmentos del texto en lugar de reenviar la página completa.
7. **Lee el estado de la página** (`check` y `runs` del usuario) para confirmar que pasó.

### Componentes de la plantilla

- Cabecera con logo y crédito ("Taller DiDi Builders · Preparado por Muno Labs" o el que corresponda)
- Título y una frase de hallazgo con las cifras dibujadas desde los datos
- Fila de 4 tarjetas KPI (la del caso a revisar con borde gris oscuro y cifra naranja)
- Mapa de calor ciudad × canal (escala de `#FFF4EF` a `#FC4C02`, cifras en negrita de 19 px en `#3C2F38`, recuadro gris en los atípicos)
- Dispersión con el caso destacado en naranja (rombo) y los demás en gris
- Dos series diarias apiladas (mejor que un eje doble) con una franja `#FFDCD2` marcando el periodo raro
- Barras horizontales ordenadas con la categoría protagonista en naranja y el resto en `#9A8F96`; en pantallas angostas el rótulo va arriba de cada barra
- Tooltip propio dentro de cada gráfico, cierre en barra oscura y notas en `<details>`

## Marca DiDi en los gráficos (resumen de la guía `marca-didi`)

Si el skill `marca-didi` está instalado, léelo. Reglas mínimas:

- **Lienzo siempre blanco `#FFFFFF`**: los acentos solo cumplen 3:1 sobre blanco.
- **Serie protagonista:** `#FC4C02`. **Comparativa:** `#0056EF` o `#3C2F38`. **Contexto:** `#9A8F96`. **Positivo:** `#3AA537` (solo barras, puntos o texto grande).
- **Ejes, etiquetas y títulos:** `#3C2F38`; texto secundario `#6E626B`; líneas de cuadrícula `#E9E8E9` o `#CFC9CC`.
- **Nunca** amarillo `#FFB300` en barras, líneas o bordes sobre blanco; nunca naranja o verde sobre `#F5EDEB`, `#E9E8E9` o `#FFDCD2`.
- No hay rojo oficial: marca las alertas con naranja más una etiqueta o flecha que lo diga en palabras.
- Mismo significado de color en todo el dashboard y fuente visible de cada cifra.
- Tipografía: `'Didi Sans', Arial, Helvetica, sans-serif`. Logo real, positivo, solo sobre blanco y sin recolorear.
- Formato colombiano: punto de miles y coma decimal (`d3.formatLocale({decimal: ',', thousands: '.', grouping: [3]})`), fechas con meses en español.

## Guía para escoger el gráfico

### Según lo que quieres mostrar

| Qué muestras | Mejor gráfico | Alternativas |
| --- | --- | --- |
| **Tendencia en el tiempo** | Línea | Área (si es acumulado o composición) |
| **Comparación entre categorías** | Barras verticales | Barras horizontales (muchas categorías), piruleta |
| **Ranking** | Barras horizontales | Puntos, pendiente (dos periodos) |
| **Parte de un todo** | Barras apiladas | Treemap (jerárquico), waffle |
| **Composición en el tiempo** | Área apilada | Barras 100% apiladas (si importa la proporción) |
| **Distribución** | Histograma | Caja (comparar grupos), violín, puntos |
| **Relación entre 2 variables** | Dispersión | Burbujas (tercera variable en el tamaño) |
| **Relación entre muchas variables** | Mapa de calor (matriz de correlación) | Matriz de dispersión |
| **Patrones geográficos** | Coropletas | Mapa de burbujas, hexágonos |
| **Flujo o proceso** | Sankey | Embudo (etapas en secuencia) |
| **Red de relaciones** | Grafo de red | Diagrama de cuerdas |
| **Resultado contra meta** | Bala | Indicador (solo un KPI) |
| **Varios KPIs a la vez** | Múltiplos pequeños | Dashboard con gráficos separados |
| **Una métrica por dos dimensiones** (ciudad × canal) | Mapa de calor con la cifra en cada celda | Barras agrupadas |

### Cuándo NO usar ciertos gráficos

- **Torta:** evítala salvo con menos de 6 categorías y cuando la proporción exacta importe poco. Compara peor que las barras.
- **3D:** nunca. Distorsiona y no agrega información.
- **Doble eje:** con cuidado; sugiere correlaciones. Mejor dos gráficos apilados con el mismo eje de tiempo.
- **Barras apiladas con muchas categorías:** los segmentos del medio no se comparan. Usa múltiplos pequeños o barras agrupadas.
- **Anillo:** los mismos problemas de la torta; como mucho para un KPI.

## Patrones en Python (para imágenes)

### Configuración y estilo

```python
import matplotlib
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
from matplotlib.colors import LinearSegmentedColormap
import seaborn as sns
import pandas as pd
import numpy as np

# Primero el estilo, después la tipografía (el estilo pisa las fuentes)
plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams.update({
    'figure.figsize': (10, 6), 'figure.dpi': 150,
    'font.family': 'sans-serif', 'font.sans-serif': ['Arial', 'Liberation Sans', 'DejaVu Sans'],
    'font.size': 11, 'axes.titlesize': 14, 'axes.titleweight': 'bold',
    'axes.labelsize': 11, 'xtick.labelsize': 10, 'ytick.labelsize': 10, 'legend.fontsize': 10,
    'axes.unicode_minus': False,
    'text.color': '#3C2F38', 'axes.labelcolor': '#3C2F38', 'xtick.color': '#6E626B', 'ytick.color': '#6E626B',
})

# Paleta DiDi
NARANJA, GRIS, AZUL, VERDE, CONTEXTO, SECUNDARIO = '#FC4C02', '#3C2F38', '#0056EF', '#3AA537', '#9A8F96', '#6E626B'
PALETA_CATEGORICA = [NARANJA, AZUL, GRIS, VERDE, CONTEXTO]
DIDI_SECUENCIAL = LinearSegmentedColormap.from_list('didi', ['#FFF4EF', NARANJA])
```

### Línea (serie de tiempo)

```python
fig, ax = plt.subplots(figsize=(10, 6))
for (etiqueta, grupo), color in zip(df.groupby('categoria'), PALETA_CATEGORICA):
    ax.plot(grupo['fecha'], grupo['valor'], label=etiqueta, linewidth=2, color=color)
ax.set_title('El hallazgo en una frase', loc='left')
ax.set_xlabel('Fecha'); ax.set_ylabel('Valor')
ax.legend(loc='upper left', frameon=True)
ax.spines[['top', 'right']].set_visible(False)
fig.autofmt_xdate()
plt.tight_layout()
plt.savefig('tendencia.png', dpi=150, bbox_inches='tight', facecolor='white')
```

### Barras horizontales (ranking)

```python
fig, ax = plt.subplots(figsize=(10, 6))
orden = df.sort_values('metrica', ascending=True)
colores = [NARANJA if c == protagonista else CONTEXTO for c in orden['categoria']]
barras = ax.barh(orden['categoria'], orden['metrica'], color=colores)
for b in barras:
    ax.text(b.get_width() * 1.01, b.get_y() + b.get_height() / 2, f'{b.get_width():,.0f}'.replace(',', '.'), va='center')
ax.set_title('La categoría protagonista lidera con X', loc='left')
ax.spines[['top', 'right']].set_visible(False)
plt.tight_layout()
plt.savefig('ranking.png', dpi=150, bbox_inches='tight', facecolor='white')
```

### Histograma (distribución)

```python
fig, ax = plt.subplots(figsize=(10, 6))
ax.hist(df['valor'], bins=30, color=AZUL, edgecolor='white', alpha=0.85)
media, mediana = df['valor'].mean(), df['valor'].median()
ax.axvline(media, color=NARANJA, linestyle='--', linewidth=1.5, label=f'Media: {media:,.1f}')
ax.axvline(mediana, color=GRIS, linestyle=':', linewidth=1.5, label=f'Mediana: {mediana:,.1f}')
ax.set_title('Distribución de valores', loc='left')
ax.set_xlabel('Valor'); ax.set_ylabel('Frecuencia'); ax.legend()
ax.spines[['top', 'right']].set_visible(False)
plt.tight_layout()
plt.savefig('histograma.png', dpi=150, bbox_inches='tight', facecolor='white')
```

### Mapa de calor

```python
fig, ax = plt.subplots(figsize=(10, 8))
tabla = df.pivot_table(index='fila', columns='columna', values='metrica', aggfunc='sum')
sns.heatmap(tabla, annot=True, fmt=',.0f', cmap=DIDI_SECUENCIAL, linewidths=0.5, ax=ax,
            cbar_kws={'label': 'Métrica'}, annot_kws={'color': GRIS, 'fontweight': 'bold'})
ax.set_title('La métrica por fila y columna', loc='left')
plt.tight_layout()
plt.savefig('mapa_calor.png', dpi=150, bbox_inches='tight', facecolor='white')
```

### Múltiplos pequeños

```python
cats = df['categoria'].unique()
n_cols = min(3, len(cats)); n_filas = (len(cats) + n_cols - 1) // n_cols
fig, axes = plt.subplots(n_filas, n_cols, figsize=(5 * n_cols, 4 * n_filas), sharex=True, sharey=True)
axes = np.atleast_1d(axes).flatten()
for i, cat in enumerate(cats):
    sub = df[df['categoria'] == cat]
    axes[i].plot(sub['fecha'], sub['valor'], color=PALETA_CATEGORICA[i % len(PALETA_CATEGORICA)])
    axes[i].set_title(cat, fontsize=12)
    axes[i].spines[['top', 'right']].set_visible(False)
for j in range(i + 1, len(axes)):
    axes[j].set_visible(False)
fig.suptitle('Tendencia por categoría', fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('multiplos.png', dpi=150, bbox_inches='tight', facecolor='white')
```

### Formato de números (estilo colombiano)

```python
def formato(valor, tipo='numero'):
    """Punto de miles y coma decimal; abreviado con mil y M."""
    def es(x, dec=0):
        return f'{x:,.{dec}f}'.replace(',', '§').replace('.', ',').replace('§', '.')
    if tipo == 'pesos':
        if abs(valor) >= 1e12: return f'COP {es(valor / 1e12, 1)} billones'
        if abs(valor) >= 1e6: return f'COP {es(valor / 1e6, 1)} M'
        if abs(valor) >= 1e3: return f'COP {es(valor / 1e3, 1)} mil'
        return f'COP {es(valor)}'
    if tipo == 'porcentaje':
        return f'{es(valor, 1)}%'
    if abs(valor) >= 1e6: return f'{es(valor / 1e6, 1)} M'
    if abs(valor) >= 1e3: return f'{es(valor / 1e3, 1)} mil'
    return es(valor)

ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, p: formato(x, 'pesos')))
```

### Gráficos interactivos con Plotly

```python
import plotly.express as px
fig = px.line(df, x='fecha', y='valor', color='categoria', title='Tendencia interactiva',
              labels={'valor': 'Valor', 'fecha': 'Fecha'}, color_discrete_sequence=PALETA_CATEGORICA)
fig.update_layout(hovermode='x unified', plot_bgcolor='white', paper_bgcolor='white',
                  font=dict(family='Arial', color='#3C2F38'), separators=',.')
fig.write_html('grafico_interactivo.html')
```

## Principios de diseño

### Color

- **Úsalo con intención:** el color codifica datos, no decora.
- **Resalta la historia:** el naranja para el hallazgo; gris para el resto.
- **Datos ordenados:** un solo tono de claro a oscuro (de `#FFF4EF` a `#FC4C02`).
- **Datos divergentes:** dos tonos con un punto medio neutro (azul `#0056EF`, gris claro, naranja `#FC4C02`).
- **Categorías:** como mucho 5 o 6 colores distintos.
- **Evita depender solo de rojo y verde:** usa azul y naranja como par principal.

### Tipografía

- **El título dice el hallazgo:** "Meta cuesta 6 veces más que Apple Search Ads" en vez de "Costo por canal".
- **El subtítulo da contexto:** periodo, filtros y fuente.
- **Etiquetas legibles:** nunca rotadas 90° si se puede evitar; acórtalas o pártelas en dos líneas.
- **Etiquetas de datos:** en los puntos clave, no en todos.
- **Anotaciones:** señala puntos específicos con texto.

### Diagramación

- **Quita lo que no informa:** cuadrículas, bordes y fondos innecesarios.
- **Ordena con sentido:** por valor, salvo que haya un orden natural (meses, etapas).
- **Proporción:** series de tiempo más anchas que altas (de 3:1 a 2:1).
- **Espacio en blanco:** no amontones gráficos.

### Exactitud

- **Las barras empiezan en cero.** Siempre.
- **Las líneas pueden no empezar en cero** si la variación es lo importante.
- **Escalas iguales entre paneles** cuando se comparan.
- **Muestra la incertidumbre:** rangos o intervalos cuando los datos son inciertos.
- **Rotula los ejes** con unidades.

## Accesibilidad

### Daltonismo

- Nunca distingas series solo por color: agrega formas (rombo contra círculo), patrones (rayado), estilos de línea o rótulos directos.
- Prueba con un simulador de daltonismo.

### Lectores de pantalla

- Cada `svg` lleva `role="img"` y un `aria-label` con el hallazgo.
- Ofrece una tabla con los datos cuando el gráfico sea la única forma de verlos.
- Títulos y etiquetas con significado.

### General

- Contraste suficiente entre datos y fondo (ver reglas de marca).
- Texto de 12 px como mínimo en etiquetas y 14 px en títulos.
- No transmitas información solo con la posición: agrega rótulos.
- ¿Se entiende impreso en blanco y negro?

### Lista de chequeo

- [ ] Funciona sin color (formas, patrones o rótulos)
- [ ] Texto legible al zoom normal y a 400 px de ancho
- [ ] El título dice el hallazgo
- [ ] Ejes con unidades
- [ ] La leyenda no tapa datos
- [ ] Fuente de los datos y periodo visibles
- [ ] Cifras recalculadas y coincidentes con tu referencia

## Tarjeta de hallazgos (para imágenes)

El gráfico muestra cómo son los datos; la tarjeta dice "¿y qué?". Úsala junto a los gráficos en reportes, publicaciones o presentaciones para personas no técnicas. `scripts/graficos_png.py` tiene el código completo.

- Una tarjeta por hallazgo: número, título que dice la conclusión, cifra grande, explicación de la cifra y una o dos líneas de lectura.
- Cifra de 28 pt o más en el color del hallazgo: naranja `#FC4C02` (alerta o protagonista), verde `#3AA537` (positivo), azul `#0056EF` (neutro).
- Tarjetas blancas con borde `#E9E8E9` y una franja de color a la izquierda.
- Al final, una barra `#3C2F38` con la conclusión en blanco.

Para unir gráficos y tarjeta en una sola imagen (lectura en celular), pega las dos imágenes una debajo de la otra con PIL y 30 px de espacio, igualando el ancho.
