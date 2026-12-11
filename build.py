"""Arma index.html (un solo archivo) desde src/.  Uso: npm install && python3 build.py"""
import pathlib, subprocess, re, hashlib, base64
def con_csp(html, politica):
    """Calcula el sha256 de cada <script> en línea y mete la política CSP en <head>."""
    hashes = []
    for m in re.finditer(r'<script(\s[^>]*)?>([\s\S]*?)</script>', html):
        attrs = m.group(1) or ''
        if 'src=' in attrs: continue
        hashes.append("'sha256-" + base64.b64encode(hashlib.sha256(m.group(2).encode('utf-8')).digest()).decode() + "'")
    pol = politica.replace('{HASHES}', ' '.join(dict.fromkeys(hashes)))
    meta = f'<meta http-equiv="Content-Security-Policy" content="{pol}">\n'
    return html.replace('<meta charset="utf-8">\n', '<meta charset="utf-8">\n' + meta, 1), len(hashes)

R = pathlib.Path(__file__).parent; s = R/'src'; tmp = R/'dist'; tmp.mkdir(exist_ok=True)
subprocess.run([str(R/'node_modules/.bin/esbuild'), str(s/'visor.js'), '--bundle', '--format=iife', '--minify',
                '--legal-comments=none', '--outfile=' + str(tmp/'visor.bundle.js')], check=True)
h = (s/'xinas.html').read_text()
h = h.replace('/*FONT*/', (s/'font.css').read_text().strip(), 1)
import json
dic = ''.join(f"window.I18N=window.I18N||{{}};I18N.{k}={json.dumps(json.loads((s/'i18n'/(k+'.json')).read_text()), ensure_ascii=False)};\n" for k in ('en','fr'))
h = h.replace('/*IDIOMA*/', dic + (s/'idioma.js').read_text(), 1)
h = h.replace('/*PLANTA*/', (s/'planta.js').read_text(), 1)
h = h.replace('/*QR*/', (s/'qr.js').read_text(), 1)
h = h.replace('/*APP*/', (s/'app.js').read_text(), 1)
h = h.replace('/*VISOR*/', (tmp/'visor.bundle.js').read_text().replace('</script', '<\\/script'), 1)
# copia sin CSP para la vista de artefacto de claude.ai (allí el visor inyecta sus propios scripts)
(tmp/'artefacto.html').write_text(h)
# seguridad: política de contenido con el hash de cada script en línea (se recalcula en cada build)
CSP = ("default-src 'self'; script-src 'self' {HASHES}; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; "
       "font-src 'self' data:; media-src 'self' blob: data:; connect-src 'self' https://endeles.hectorcruz.com.mx https://hectorcruz.com.mx; "
       "worker-src 'self'; manifest-src 'self'; object-src 'none'; base-uri 'none'; form-action 'none'")
h, n = con_csp(h, CSP)
(R/'index.html').write_text(h)
print('index.html', len(h), 'bytes ·', n, 'scripts con hash')
