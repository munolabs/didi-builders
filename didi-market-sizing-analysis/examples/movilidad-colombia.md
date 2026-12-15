# Ejemplo DiDi: viajes por aplicación en Colombia (diciembre de 2026)

Caso real del Taller DiDi Builders. El resultado publicado está en `templates/tamano-mercado.html` y el cálculo en `scripts/modelo_ride_hailing.py`. Úsalo como modelo cuando dimensiones un mercado donde DiDi ya opera.

## Definición del mercado

- **Qué se mide:** gasto de los pasajeros en viajes pedidos por app (carro, taxi y moto) en Colombia, en pesos corrientes
- **Desde dónde:** DiDi, que ya es un jugador establecido, no un entrante
- **Horizonte:** hoy y 3 años (2029)

## Cálculo de abajo hacia arriba (principal)

```
viajes por usuario-app al mes = (km de DiDi en el año / km por viaje) / usuarios activos promedio de DiDi / 12
viajes al año = usuarios activos de las 4 apps grandes × viajes por usuario-app × 12 × (1 + peso de otras apps)
TAM = viajes al año × tarifa promedio
```

Medir viajes por usuario-app, y no por persona, evita estimar cuántas personas tienen varias apps.

| Variable | Bajo | Base | Alto | Origen |
| --- | --- | --- | --- | --- |
| Usuarios activos de las 4 apps (cierre 4T 2025) | 14,7 M | 14,7 M | 14,7 M | Dato: Sensor Tower |
| Km recorridos por DiDi en 2025 | 1.370 M | 1.370 M | 1.370 M | Dato: DiDi vía Portafolio |
| Usuarios activos promedio de DiDi en el 4T 2025 | 5,35 M | 5,35 M | 5,35 M | Dato: Sensor Tower |
| Km por viaje | 9 | 7 | 6 | Supuesto |
| Peso de otras apps | 5% | 8% | 12% | Supuesto |
| Tarifa promedio | COP 11.000 | COP 14.000 | COP 18.000 | Supuesto anclado en cotizaciones públicas |
| Comisión de la plataforma | 15% | 20% | 25% | Supuesto |
| Peso de las ciudades de DiDi | 75% | 85% | 90% | Supuesto |
| Participación de DiDi | 30% | 32,7% | 35% | Proxy de usuarios activos |
| Crecimiento anual a 2029 | 5% | 10% | 15,55% | Alto: CAGR de un reporte pago |

## Resultados (escenario base)

- TAM: COP 8,1 billones en viajes (≈ USD 2.320 M); unos COP 1,6 billones de ingreso de plataformas
- SAM: COP 6,6 billones (ciudades de DiDi, sin corporativo)
- SOM hoy: COP 2,2 billones; SOM 2029: COP 2,9 billones

## Lecciones que ya están en el SKILL.md

1. **Jugador establecido:** la regla de capturar 2–5% del SAM es para entrantes. Para DiDi el SOM parte de su participación actual.
2. **Triangulación honesta:** el reporte pago (USD 880 M) no dice si mide gasto o ingreso, y quedó a 1,9 veces del ingreso de plataformas y a 0,38 veces del gasto. Ninguna comparación cayó dentro del 30%, y se dijo así en el informe.
3. **Contraste local:** Bogotá hace 12,1 M de viajes al día y las plataformas son cerca del 3% (encuestas de movilidad): ≈363.000 viajes al día, 23% de los 1,6 M diarios del modelo. Sirve como orden de magnitud.
4. **Método por valor:** 10 minutos ahorrados por viaje al valor de la hora del salario mínimo dan COP 1.536, el 11% de la tarifa. En un mercado maduro el usuario no paga por tiempo sino por acceso, seguridad y comodidad, así que el método por valor no sirve para el TAM.
5. **Qué pedir a DiDi:** tarifa promedio, km por viaje y comisión real cierran el rango más que cualquier fuente externa.
