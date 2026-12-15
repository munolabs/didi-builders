"""Modelo de abajo hacia arriba para viajes por aplicación (ride-hailing).

Calcula TAM (gasto en viajes), ingreso de plataformas, SAM y SOM con tres
escenarios (bajo, base, alto). Los valores por defecto son los del caso
Colombia, diciembre de 2026 (ver examples/movilidad-colombia.md).

Uso:
    python3 modelo_ride_hailing.py              # imprime los tres escenarios
    python3 modelo_ride_hailing.py --json       # salida en JSON

Cambia los DATOS y los SUPUESTOS de abajo antes de usarlo en otro país,
otra fecha u otra empresa. Marca cada valor como dato (con fuente) o
supuesto en el informe.
"""
import json
import sys

# ---- DATOS (cada uno con su fuente en el informe) ----
TRM = 3507.07                 # COP por USD; TRM del 12 al 14 de dic de 2026
SMMLV = 1_750_905             # salario mínimo mensual 2026 (Decreto 1469 de 2025)
KM_EMPRESA_ANO = 1_370e6      # km recorridos por DiDi en 2025 (DiDi vía Portafolio)
USUARIOS_EMPRESA_PROM = 5.35e6  # usuarios activos promedio de DiDi, 4T 2025 (Sensor Tower)
USUARIOS_TOP4 = 14.7e6        # usuarios activos de las 4 apps grandes al cierre del 4T 2025
REPORTE_PAGO_USD = 0.88e9     # tamaño 2025 de un reporte pago (no aclara si es gasto o ingreso)

# ---- SUPUESTOS por escenario ----
ESCENARIOS = {
    "bajo": dict(km_viaje=9, tarifa=11_000, comision=0.15, otras_apps=0.05, peso_ciudades=0.75, participacion=0.30, crecimiento=0.05),
    "base": dict(km_viaje=7, tarifa=14_000, comision=0.20, otras_apps=0.08, peso_ciudades=0.85, participacion=0.327, crecimiento=0.10),
    "alto": dict(km_viaje=6, tarifa=18_000, comision=0.25, otras_apps=0.12, peso_ciudades=0.90, participacion=0.35, crecimiento=0.1555),
}
EXCLUSION_CORPORATIVO = 0.05  # parte del gasto que el SAM deja fuera
ANOS_SOM = 3


def modelo(km_viaje, tarifa, comision, otras_apps, peso_ciudades, participacion, crecimiento):
    viajes_empresa = KM_EMPRESA_ANO / km_viaje
    viajes_usuario_mes = viajes_empresa / USUARIOS_EMPRESA_PROM / 12
    viajes_ano = USUARIOS_TOP4 * viajes_usuario_mes * 12 * (1 + otras_apps)
    tam = viajes_ano * tarifa
    sam = tam * peso_ciudades * (1 - EXCLUSION_CORPORATIVO)
    som_hoy = sam * participacion
    return {
        "viajes_usuario_mes": viajes_usuario_mes,
        "viajes_ano": viajes_ano,
        "tam_gasto": tam,
        "tam_ingreso_plataformas": tam * comision,
        "sam": sam,
        "som_hoy": som_hoy,
        f"som_{ANOS_SOM}_anos": som_hoy * (1 + crecimiento) ** ANOS_SOM,
    }


def valor_tiempo(viajes_ano, minutos_ahorrados=10, horas_mes=190, tarifa=14_000):
    hora = SMMLV / horas_mes
    por_viaje = hora * minutos_ahorrados / 60
    return {"valor_hora": hora, "valor_por_viaje": por_viaje, "parte_de_la_tarifa": por_viaje / tarifa, "total": viajes_ano * por_viaje}


def main():
    res = {k: modelo(**v) for k, v in ESCENARIOS.items()}
    base = res["base"]
    res["por_valor"] = valor_tiempo(base["viajes_ano"])
    ingreso_usd = base["tam_ingreso_plataformas"] / TRM
    gasto_usd = base["tam_gasto"] / TRM
    res["contraste_reporte_pago"] = {
        "reporte_usd": REPORTE_PAGO_USD,
        "veces_sobre_ingreso": REPORTE_PAGO_USD / ingreso_usd,
        "veces_sobre_gasto": REPORTE_PAGO_USD / gasto_usd,
    }
    if "--json" in sys.argv:
        print(json.dumps(res, indent=1, ensure_ascii=False))
        return
    print("COP billones (millones de millones)   bajo    base    alto")
    for k in ("tam_gasto", "tam_ingreso_plataformas", "sam", "som_hoy", f"som_{ANOS_SOM}_anos"):
        print(f"{k:38s}" + "".join(f"{res[e][k] / 1e12:8.2f}" for e in ("bajo", "base", "alto")))
    print(f"\nViajes por usuario-app al mes (base): {base['viajes_usuario_mes']:.2f}")
    print(f"Viajes al año (base): {base['viajes_ano'] / 1e6:,.0f} M")
    print(f"TAM base en USD: {gasto_usd / 1e6:,.0f} M · ingreso de plataformas: {ingreso_usd / 1e6:,.0f} M")
    c = res["contraste_reporte_pago"]
    print(f"Reporte pago: {c['veces_sobre_ingreso']:.2f} veces el ingreso de plataformas, {c['veces_sobre_gasto']:.2f} veces el gasto")
    v = res["por_valor"]
    print(f"Por valor: COP {v['valor_por_viaje']:,.0f} por viaje ({v['parte_de_la_tarifa']:.0%} de la tarifa)")


if __name__ == "__main__":
    main()
