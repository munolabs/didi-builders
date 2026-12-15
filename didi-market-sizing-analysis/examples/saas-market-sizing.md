# Ejemplo de dimensionamiento SaaS: email marketing con IA para comercio electrónico

Cálculo completo de TAM, SAM y SOM para una startup SaaS B2B, con metodología de abajo hacia arriba y de arriba hacia abajo. Las cifras son ilustrativas.

## Contexto de la empresa

**Producto:** plataforma de automatización de email marketing con IA
**Cliente objetivo:** empresas de comercio electrónico con más de USD 1 millón de ingresos anuales
**Geografía:** Norteamérica al inicio, con expansión global planeada
**Precio:** USD 500 al mes en promedio (escala con el volumen de correos)
**Horizonte:** oportunidad de mercado a 3–5 años

## Metodología 1: de abajo hacia arriba (principal)

### Paso 1: definir los segmentos de clientes

**Criterios del segmento:**

- Empresas de comercio electrónico (marcas propias y vendedores en marketplaces)
- Más de USD 1 millón de ingresos anuales
- Con sede en Norteamérica
- Que ya usan email marketing

**Desglose por segmento:**

| Segmento | Ingreso anual | Cantidad | Valor anual por contrato | Prioridad |
| --- | --- | --- | --- | --- |
| E-commerce pequeño | USD 1–5 M | 85.000 | USD 3.600 | Alta |
| E-commerce mediano | USD 5–50 M | 18.000 | USD 9.600 | Alta |
| E-commerce grande | Más de USD 50 M | 2.500 | USD 24.000 | Media |

**Fuentes:**

- U.S. Census Bureau: número de negocios de comercio electrónico
- Shopify, BigCommerce y WooCommerce: número de comercios publicado
- Statista: estadísticas de comercio electrónico
- LinkedIn Sales Navigator: validación con búsqueda de empresas

### Paso 2: calcular el TAM (mercado total direccionable)

**Fórmula:**

```
TAM = Σ (empresas del segmento × valor anual por contrato)
```

**Cálculo:**

```
E-commerce pequeño:  85.000 × USD 3.600  = USD 306 M
E-commerce mediano:  18.000 × USD 9.600  = USD 173 M
E-commerce grande:    2.500 × USD 24.000 = USD 60 M
                                          ----------
TAM (Norteamérica):                       USD 539 M
```

**Multiplicador de expansión global:**

- Norteamérica = 35% del comercio electrónico global
- TAM global = USD 539 M / 0,35 = USD 1.540 M

**TAM = USD 1.540 M global, USD 539 M en Norteamérica**

### Paso 3: calcular el SAM (mercado disponible que se puede servir)

**Filtros aplicados:**

1. **Filtro geográfico: solo Norteamérica (años 1 y 2)**
   - TAM base: USD 539 M
   - Filtro: 100% (se arranca en Norteamérica)
   - Resultado: USD 539 M

2. **Filtro de capacidad del producto: clientes listos para IA**
   - Clientes listos para adoptar email marketing con IA
   - Excluye: empresas con necesidades básicas de correo
   - Filtro: 45% (según datos de encuesta)
   - Resultado: USD 539 M × 0,45 = USD 242 M

3. **Filtro de herramienta actual: mercado dispuesto a cambiar**
   - Clientes con herramientas actuales que cambiarían
   - Excluye: quienes cambiaron hace poco o tienen soluciones propias
   - Filtro: 70% (típico en SaaS B2B)
   - Resultado: USD 242 M × 0,70 = USD 169 M

**SAM = USD 169 M**

**SAM por segmento:**

```
E-commerce pequeño:  USD 306 M × 0,45 × 0,70 = USD 96 M (57%)
E-commerce mediano:  USD 173 M × 0,45 × 0,70 = USD 54 M (32%)
E-commerce grande:   USD 60 M × 0,45 × 0,70  = USD 19 M (11%)
```

### Paso 4: calcular el SOM (mercado que se puede obtener)

**Supuestos de participación:**

**Meta del año 3: 2,5% del SAM**

- Participación típica de un nuevo entrante
- Requiere buen ajuste producto-mercado
- Supone USD 10 M de inversión para salir al mercado

**Meta del año 5: 5% del SAM**

- Alcanzable con escala y marca
- Requiere ventas y marketing efectivos
- Supone inversión adicional para crecer

**Cálculo:**

```
SOM (año 3) = USD 169 M × 2,5% = USD 4,2 M de ingreso recurrente anual
SOM (año 5) = USD 169 M × 5,0% = USD 8,5 M de ingreso recurrente anual
```

**SOM por segmento (año 5):**

```
E-commerce pequeño:  USD 96 M × 5% = USD 4,8 M (565 clientes)
E-commerce mediano:  USD 54 M × 5% = USD 2,7 M (281 clientes)
E-commerce grande:   USD 19 M × 5% = USD 1,0 M (42 clientes)
                                     ----------
Total:                               USD 8,5 M (888 clientes)
```

### Resumen de abajo hacia arriba

| Métrica | Norteamérica | Notas |
| --- | --- | --- |
| **TAM** | USD 539 M | Todo el e-commerce con más de USD 1 M de ingresos |
| **SAM** | USD 169 M | Listos para IA y dispuestos a cambiar |
| **SOM (año 3)** | USD 4,2 M | 2,5% de participación, 495 clientes |
| **SOM (año 5)** | USD 8,5 M | 5% de participación, 888 clientes |

## Metodología 2: de arriba hacia abajo (validación)

### Paso 1: identificar la categoría total

**Categoría:** software de email marketing
**Fuente:** reporte de participación de mercado de Gartner (2024)

**Mercado global de software de email marketing:**

- Tamaño: USD 7.500 M (2024)
- Crecimiento: 12% anual compuesto
- Geografía: mundial

**Fuente:** Gartner, "Market Share: Email Marketing Software, Worldwide, 2024"

### Paso 2: aplicar el filtro geográfico

- Norteamérica = 40% del gasto global en software
- Email marketing en Norteamérica = USD 7.500 M × 0,40 = USD 3.000 M

### Paso 3: aplicar los filtros de segmento

**Foco en comercio electrónico:**

- El email marketing de e-commerce = 25% del total
- Segmento e-commerce = USD 3.000 M × 0,25 = USD 750 M

**Filtro de más de USD 1 M de ingresos:**

- Empresas con más de USD 1 M = 65% del mercado de e-commerce
- TAM = USD 750 M × 0,65 = USD 488 M

**Subconjunto con IA:**

- Email marketing con IA = 35% del mercado (crece rápido)
- SAM = USD 488 M × 0,35 = USD 171 M

### Resumen de arriba hacia abajo

| Métrica | Valor | Cálculo |
| --- | --- | --- |
| **TAM** | USD 488 M | Email marketing de e-commerce en Norteamérica, más de USD 1 M |
| **SAM** | USD 171 M | Subconjunto con IA |

## Triangulación y validación

### Comparar metodologías

| Métrica | Abajo hacia arriba | Arriba hacia abajo | Diferencia |
| --- | --- | --- | --- |
| **TAM** | USD 539 M | USD 488 M | +10% |
| **SAM** | USD 169 M | USD 171 M | −1% |

**Resultado:** muy buena coincidencia (menos de 2% de diferencia en el SAM).

**Por qué importa la coincidencia:**

- Dos métodos a menos de 10% de distancia dan alta confianza
- Una diferencia de 1% en el SAM es excepcional
- Usa el de abajo hacia arriba como principal (más detallado)
- Usa el de arriba hacia abajo como validación

### Validación con empresas públicas

**Klaviyo (cotiza en bolsa, KVYO):**

- Ingresos 2024: cerca de USD 700 M
- Foco: email y SMS para comercio electrónico
- Participación: cerca de 46% de nuestro SAM
- Confirma que existe un mercado grande de email para e-commerce

**Mailchimp (de Intuit):**

- Ingresos 2024: cerca de USD 800 M (estimado)
- Foco más amplio, incluye pymes
- Base importante de clientes de e-commerce

**Validación:** los líderes tienen ingresos de USD 700–800 M, lo que respalda un TAM global de más de USD 1.500 M.

### Pruebas de sentido común

**Número de clientes:**

- 888 clientes en el año 5 (5% de participación) es razonable
- Implica unos 14.000 clientes direccionables en total
- Coincide con las cerca de 105.000 empresas de e-commerce de más de USD 1 M en Norteamérica

**Ingreso promedio:**

- USD 8,5 M / 888 clientes = USD 9.571 por contrato
- Dentro del rango esperado de USD 3.600 a 24.000 por segmento
- El promedio ponderado tiene sentido con esa mezcla de segmentos

**Participación de mercado:**

- 5% en el año 5 es alcanzable para una startup bien financiada
- Mucho menor que Klaviyo (46%), apropiado para un entrante
- Deja espacio para crecer después del año 5

## Proyecciones de crecimiento

### Supuestos de crecimiento del mercado

**Mercado de email marketing: 12% anual compuesto**

- Fuente: pronóstico de Gartner
- Motores: crecimiento del e-commerce y adopción de automatización

**Subconjunto con IA: 25% anual compuesto**

- Más alto que el mercado general
- La adopción de IA en marketing se acelera
- Más empresas buscan herramientas con IA

### Evolución del SAM a 5 años

| Año | SAM | Crecimiento | Notas |
| --- | --- | --- | --- |
| 2026 | USD 169 M | — | Punto de partida |
| 2027 | USD 211 M | +25% | Se acelera la adopción de IA |
| 2028 | USD 264 M | +25% | Empieza la adopción masiva |
| 2029 | USD 330 M | +25% | La IA se vuelve requisito |
| 2030 | USD 413 M | +25% | Madurez del mercado |

**Impacto de un SAM que crece:**

- Un SOM de 5% sobre un SAM de USD 413 M en el año 5 = USD 20,6 M potenciales
- Da margen para crecer
- Permite ir más allá del 5% inicial

## Contexto competitivo

### Distribución de participación

**Líderes actuales:**

- Klaviyo: cerca de 46%
- Mailchimp: cerca de 35%
- Otros: cerca de 19% (fragmentado)

**Dinámica del mercado:**

- Dos jugadores dominantes
- Muchos competidores pequeños
- Oportunidad en un posicionamiento diferenciado por IA
- Patrón típico de consolidación en SaaS

**Implicaciones para el SOM:**

- Una participación de 5% exige una diferenciación fuerte
- Las capacidades de IA podrían llevar a 10–15% en el largo plazo
- Posible adquisición si no se alcanza escala

## Validación de la tesis de inversión

### Puntaje de la oportunidad: fuerte

**A favor:**

- Mercado grande: TAM global de más de USD 1.500 M
- Mercado que crece: 12% anual, 25% en el subconjunto con IA
- Direccionable: SAM de USD 169 M con un camino claro a los clientes
- Alcanzable: USD 8,5 M de ingreso recurrente en el año 5
- Validado: empresas públicas prueban que el mercado existe

**Riesgos:**

- Competencia: Klaviyo y Mailchimp son fuertes
- Costos de cambio: los clientes ya invirtieron en sus herramientas
- Participación: llegar a 5% exige una ejecución excelente

**Veredicto:** la oportunidad respalda un resultado de escala de capital de riesgo (posible salida de más de USD 100 M).

## Presentación a inversionistas

### Lámina 1: resumen de la oportunidad

```
Email marketing con IA para comercio electrónico

TAM: USD 1.500 M global, USD 539 M en Norteamérica
SAM: USD 169 M (e-commerce listo para IA)
SOM: USD 8,5 M de ingreso recurrente en el año 5 (5% de participación)

El mercado crece 25% al año (subconjunto con IA)
Validado por Klaviyo (USD 700 M de ingresos)
```

### Lámina 2: validación de abajo hacia arriba

```
Objetivo: 105.000 empresas de e-commerce (más de USD 1 M de ingresos)

Por segmento:
• Pequeñas (USD 1–5 M): 85.000 empresas × USD 3.600
• Medianas (USD 5–50 M): 18.000 × USD 9.600
• Grandes (más de USD 50 M): 2.500 × USD 24.000

Año 5: 888 clientes, USD 8,5 M (5% de participación)
```

### Lámina 3: validación del mercado

```
Arriba hacia abajo: SAM de USD 171 M (Gartner + filtros)
Abajo hacia arriba: SAM de USD 169 M (menos de 2% de diferencia)

Validación con empresas públicas:
• Klaviyo: USD 700 M de ingresos (46% de participación)
• Mailchimp: USD 800 M de ingresos (de Intuit)

Demuestra un mercado grande y probado
```

## Conclusiones

**Resultados:**

- TAM: USD 1.500 M global, USD 539 M en Norteamérica
- SAM: USD 169 M (Norteamérica, clientes listos para IA)
- SOM: USD 4,2 M (año 3) y USD 8,5 M (año 5)

**Metodología:**

- De abajo hacia arriba como principal (la más detallada y creíble)
- De arriba hacia abajo como validación (menos de 2% de diferencia en el SAM)
- Validación con empresas públicas (Klaviyo, Mailchimp)

**Implicaciones de inversión:**

- El mercado respalda un resultado de escala
- 5% de participación es alcanzable con buena ejecución
- El crecimiento del mercado (25% anual) empuja a favor
- Hay espacio para un posicionamiento competitivo diferenciado

**Siguientes pasos:**

1. Validar los supuestos de precio con investigación de clientes
2. Priorizar segmentos según la capacidad comercial
3. Actualizar el SAM cada año
4. Seguir a Klaviyo y Mailchimp como referentes
5. Monitorear la adopción de IA en el segmento de e-commerce

Este dimensionamiento de abajo hacia arriba da una base defendible y basada en datos para planear el negocio y levantar capital.
