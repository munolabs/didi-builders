---
name: didi-market-sizing-analysis
description: Calcula TAM, SAM y SOM con tres métodos (de abajo hacia arriba, de arriba hacia abajo y por valor) y entrega un informe en HTML con la marca DiDi. Úsalo para dimensionar mercados, estimar ingresos direccionables, validar una oportunidad o armar un análisis de mercado para DiDi o para una propuesta.
version: '2.0.0'
---

# Dimensionamiento de mercado (TAM, SAM y SOM)

Versión 2.0 (diciembre de 2026): todo en español, reglas para jugadores ya establecidos como DiDi, triangulación honesta, plantilla de informe con la marca DiDi, script del modelo y un ejemplo real de movilidad en Colombia.

## Archivos del skill

- `templates/tamano-mercado.html`: informe publicado del caso Colombia. Es la plantilla de salida: copia su estructura, estilos y componentes.
- `scripts/modelo_ride_hailing.py`: modelo de abajo hacia arriba con escenarios bajo, base y alto. Cambia los datos y supuestos de arriba del archivo.
- `examples/movilidad-colombia.md`: el caso DiDi completo con supuestos, resultados y lecciones.
- `examples/saas-market-sizing.md`: ejemplo genérico de SaaS B2B.
- `references/data-sources.md`: fuentes de datos, con una sección para Colombia y Latinoamérica.
- `assets/didi-logo.png`: logo positivo de DiDi para la cabecera del informe.

## Conceptos

**TAM (mercado total direccionable)**

- El ingreso total si se tuviera el 100% del mercado
- Define el universo de clientes posibles
- Sirve para la visión de largo plazo

**SAM (mercado disponible que se puede servir)**

- La parte del TAM que se alcanza con el producto actual
- Aplica filtros de geografía, segmento y capacidad

**SOM (mercado que se puede obtener)**

- La participación realista en 3 a 5 años
- Tiene en cuenta competencia, recursos y dinámica del mercado

**Antes de calcular, define qué mide el número.** En marketplaces y plataformas hay dos tamaños distintos: el gasto de los usuarios (valor bruto de las transacciones) y el ingreso de la plataforma (gasto × comisión). Di siempre cuál es cuál.

## Cuándo usar cada método

**De arriba hacia abajo:** cuando existen reportes de mercado confiables. Parte del tamaño total y lo recorta. Rápido, pero puede sobrestimar y muchas veces no dice qué mide.

**De abajo hacia arriba:** cuando se conocen los clientes o el uso. Es el más creíble y el que va como cálculo principal.

**Por valor:** para categorías nuevas. Estima cuánto vale el problema resuelto y cuánto pagaría el cliente. En mercados maduros suele explicar solo una parte del precio: en ese caso dilo y no lo uses para el TAM.

## Método 1: de arriba hacia abajo

1. Busca el tamaño de la categoría en reportes de investigación
2. Aplica el filtro geográfico
3. Aplica los filtros de segmento
4. Ajusta por posición competitiva

```
TAM = tamaño total de la categoría
SAM = TAM × % geográfico × % de segmento
SOM = SAM × tasa de captura realista
```

## Método 2: de abajo hacia arriba

1. Define los segmentos de clientes
2. Estima cuántos clientes hay en cada uno
3. Estima el ingreso anual por cliente (o los viajes y la tarifa)
4. Calcula la penetración realista

```
TAM = Σ (clientes del segmento × ingreso anual por cliente)
SAM = TAM × (segmentos que puedes atender / total)
SOM = SAM × penetración realista a 3–5 años
```

**Para movilidad y otros marketplaces de uso frecuente** (ver `scripts/modelo_ride_hailing.py`):

```
viajes por usuario-app al mes = (km de la empresa / km por viaje) / usuarios activos de la empresa / 12
viajes al año = usuarios activos de las apps grandes × viajes por usuario-app × 12 × (1 + peso de otras apps)
TAM (gasto) = viajes al año × tarifa promedio
Ingreso de plataformas = TAM × comisión
```

Medir viajes por usuario-app, y no por persona, evita adivinar cuántas personas tienen varias apps.

## Método 3: por valor

```
Valor por cliente = costo del problema × % que resuelve la solución
Precio por cliente = valor × disposición a pagar (normalmente 10–30%)
TAM = clientes posibles × precio por cliente
```

Si el valor calculado es una fracción pequeña del precio real (por ejemplo, el tiempo ahorrado explica el 11% de la tarifa de un viaje), el método no captura por qué paga la gente. Repórtalo como hallazgo y no lo uses para el TAM.

## Paso a paso

### 1. Define el mercado

- Qué problema se resuelve
- Quiénes son los clientes
- Qué categoría de producto o servicio
- Qué geografía
- Qué horizonte de tiempo
- Si la empresa ya opera en ese mercado o va a entrar

### 2. Reúne los datos

Busca en la web antes de escribir cualquier cifra. Empieza por las fuentes de Colombia y Latinoamérica de `references/data-sources.md` cuando el mercado sea local. Separa siempre:

- **Dato:** viene de una fuente citable (con fecha)
- **Supuesto:** lo pones tú; va con su rango bajo y alto

### 3. Calcula el TAM

De abajo hacia arriba como principal. Documenta fuente y año de cada dato.

### 4. Calcula el SAM

Aplica filtros de geografía, producto, segmento, canal y regulación:

```
SAM = TAM × (% que cumple todos los filtros)
```

### 5. Calcula el SOM

**Si la empresa es nueva en ese mercado:** 2–5% del SAM en 3 a 5 años es lo usual. Más de 10% en 5 años es una señal de alerta.

**Si la empresa ya opera ahí (como DiDi en movilidad en Colombia):** la regla del 2–5% no aplica. El SOM parte de la participación actual (idealmente en viajes o ingresos, si no en usuarios activos) y se proyecta con escenarios: defender, ganar o perder puntos. Di de qué métrica sale la participación.

### 6. Valida y triangula

- Compara de abajo hacia arriba contra de arriba hacia abajo: lo ideal es que queden a menos de 30%
- Compara contra ingresos de empresas públicas o reportes locales
- Haz un contraste local (por ejemplo, viajes diarios en una ciudad según su encuesta de movilidad)
- **Si no cuadran, dilo en el informe** con la razón probable (definiciones distintas, por ejemplo). No ajustes supuestos solo para que coincidan.

**Señales de alerta:**

- TAM demasiado grande sin datos que lo respalden
- SOM demasiado agresivo
- Diferencia de más de 50% entre métodos sin explicación
- Cifras de empresas que no son comparables (activos, acumulados o nuevos) usadas como si lo fueran

## Consideraciones por tipo de mercado

**SaaS:** empresas objetivo × valor anual por contrato × (1 + expansión).

**Marketplaces:** valor bruto de la categoría × comisión. Reporta ambos números.

**Consumo:** usuarios × ingreso promedio por usuario × frecuencia de compra.

**Servicios B2B:** empresas objetivo × tamaño promedio del negocio × negocios al año.

**Mercados regulados (movilidad, finanzas):** suma un escenario regulatorio; un proyecto de ley puede cambiar el SAM.

## Salida: informe en HTML con la marca DiDi

Entrega una página HTML autocontenida (y publícala como artifact si la sesión lo permite) usando `templates/tamano-mercado.html` como base. Estructura:

1. Cabecera: logo de DiDi (`assets/didi-logo.png`, versión positiva, sobre fondo blanco, sin recolorear) y a la derecha "Taller DiDi Builders · Preparado por Muno Labs" o el crédito que corresponda
2. Título que dice el hallazgo (por ejemplo, "Los colombianos gastan cerca de COP 8 billones al año en viajes por app"), subtítulo y una línea con fecha, moneda y TRM usada
3. Embudo TAM → SAM → SOM hoy → SOM futuro, con barras proporcionales
4. Cálculo principal con la fórmula y 3 tarjetas de los números clave
5. Tabla de supuestos con bajo, base, alto y origen (etiqueta "dato" o "supuesto")
6. Tabla de escenarios
7. Validación cruzada: de arriba hacia abajo, contraste local y por valor, cada uno con su advertencia
8. Qué hacer con esto: qué datos internos cerrarían el rango
9. Fuentes al final

### Marca DiDi (resumen de la guía `marca-didi`)

Si el skill `marca-didi` está instalado, léelo; estas son las reglas mínimas:

- Fondo `#FFFFFF`; texto y títulos `#3C2F38`; texto secundario `#6E626B`
- Naranja `#FC4C02` solo en titulares grandes, cifras grandes, barras y bordes sobre blanco. Nunca en texto normal ni sobre `#F5EDEB`, `#E9E8E9` o `#FFDCD2`
- Bloques de apoyo en `#F5EDEB` con texto `#3C2F38`
- Secundarios: azul `#0056EF`, gris medio `#9A8F96` (solo gráficos), verde `#3AA537` solo sobre blanco
- Tipografía: `'Didi Sans', Arial, sans-serif` (DiDi Sans necesita licencia; Arial es el respaldo)
- Esquinas de 4 a 8 px; botones y etiquetas en forma de píldora
- Escribe `DiDi`, nunca `Didi` ni `DIDI`

## Errores comunes

1. **Confundir TAM con SAM:** aplica filtros realistas.
2. **SOM agresivo:** un entrante rara vez pasa de 5% en 5 años.
3. **Usar solo arriba hacia abajo:** siempre triangula.
4. **Escoger datos a conveniencia:** usa fuentes consistentes y recientes, y documenta los supuestos.
5. **Ignorar la dinámica del mercado:** crecimiento, competencia, costos de cambio y regulación.
6. **Mezclar gasto e ingreso de plataformas** sin decirlo.
7. **Inventar cifras:** cada número es un dato con fuente o un supuesto marcado.

## Inicio rápido

1. Define el mercado y si la empresa ya opera ahí
2. Busca datos y separa datos de supuestos
3. Calcula de abajo hacia arriba (adapta `scripts/modelo_ride_hailing.py` si aplica)
4. Filtra a SAM y estima SOM con la regla que corresponda
5. Triangula y reporta con honestidad lo que no cuadra
6. Arma el informe con `templates/tamano-mercado.html` y la marca DiDi
7. Cita todas las fuentes
