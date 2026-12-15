"""Prueba local de la página de un dashboard (tipo Data) antes de guardarla.

Simula la capa de datos del dashboard (dash.calc, dash.data, dash.draw) con
los CSV reales, dibuja la página en Chromium y guarda capturas a dos anchos.
Sirve para ver errores de código, cifras y diseño sin abrir el artifact.

Uso:
    python3 probar_dashboard.py pagina.html campanas=datos/campanas.csv comentarios=datos/comentarios.csv \
        [--logo /_blob/abc123=assets/didi-logo.png] [--anchos 1200,420] [--calc kpi]

- Cada argumento id=ruta.csv carga un dataset con ese id (el mismo id de datasets/<id>).
- --logo reemplaza la dirección del logo en la página por un archivo local.
- --calc imprime el resultado de una calc para comparar cifras.

Requisitos: playwright con Chromium y d3 v7 local. Si no tienes d3:
    npm pack d3@7 && tar xzf d3-7*.tgz   (deja la carpeta package/ al lado de este script)
"""
import json
import pathlib
import sys

from playwright.sync_api import sync_playwright

AQUI = pathlib.Path(__file__).resolve().parent


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        sys.exit(1)
    pagina = pathlib.Path(args[0])
    datasets, logos, anchos, calc = {}, {}, [1200, 420], None
    i = 1
    while i < len(args):
        a = args[i]
        if a == '--logo':
            k, v = args[i + 1].split('=', 1); logos[k] = pathlib.Path(v).resolve().as_uri(); i += 2; continue
        if a == '--anchos':
            anchos = [int(x) for x in args[i + 1].split(',')]; i += 2; continue
        if a == '--calc':
            calc = args[i + 1]; i += 2; continue
        k, v = a.split('=', 1)
        datasets[k] = pathlib.Path(v).read_text(encoding='utf-8')
        i += 1

    html = pagina.read_text(encoding='utf-8')
    for k, v in logos.items():
        html = html.replace(k, v)
    d3 = (AQUI / 'package' / 'dist' / 'd3.min.js').resolve().as_uri()
    stub = f"""
<script src="{d3}"></script>
<script>
window.__data = {{}};
const calcs = {{}}, draws = [];
window.dash = {{
  calc(id, o) {{ calcs[id] = o; }},
  data(id) {{
    if (window.__data[id]) return {{status: 'ok', data: window.__data[id]}};
    if (calcs[id]) {{ const ins = calcs[id].inputs.map((i) => dash.data(i).data); window.__data[id] = calcs[id].fn(...ins); return {{status: 'ok', data: window.__data[id]}}; }}
    return {{status: 'missing', data: []}};
  }},
  draw(name, fn) {{ draws.push([name, typeof fn === 'function' ? fn : (fn.update || fn.mount)]); }},
  onData(fn) {{ fn(); }}, colors: [], params() {{ return {{}}; }}, setParams() {{}}, setLink() {{}}, refresh() {{}},
}};
window.__run = () => {{ for (const [n, f] of draws) document.querySelectorAll('[data-draw="' + n + '"]').forEach((el) => f(el)); }};
</script>"""
    doc = ("<!DOCTYPE html><html><head><meta charset='utf-8'></head>"
           "<body style='margin:0;background:#eee;padding:20px'><div id='dash-root'>" + stub + html + "</div></body></html>")
    prueba = pagina.with_name('_prueba_' + pagina.name)
    prueba.write_text(doc, encoding='utf-8')

    with sync_playwright() as p:
        b = p.chromium.launch()
        for w in anchos:
            pg = b.new_page(viewport={'width': w, 'height': 900})
            errores = []
            pg.on('pageerror', lambda e: errores.append(str(e)))
            pg.goto(prueba.resolve().as_uri())
            pg.evaluate("""(ds) => {
              for (const [id, txt] of Object.entries(ds)) {
                window.__data[id] = d3.csvParse(txt, (r) => { for (const k in r) if (r[k] === '') r[k] = null; return r; });
              }
              window.__run();
            }""", datasets)
            pg.wait_for_timeout(500)
            if calc:
                print(calc, json.dumps(pg.evaluate(f"dash.data('{calc}').data"), ensure_ascii=False))
            salida = pagina.with_name(f'captura_{w}.png')
            pg.screenshot(path=str(salida), full_page=True)
            print(f'{w}px → {salida}  errores: {errores or "ninguno"}')
            pg.close()
        b.close()
    prueba.unlink()


if __name__ == '__main__':
    main()
