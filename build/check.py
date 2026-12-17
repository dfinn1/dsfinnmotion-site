#!/usr/bin/env python3
"""Smoke test of the built dsf.js: loads every page of the site in a headless browser over a stand-in
Readymag page, with all outside requests blocked. Prints JSON; exit 0 only when every page mounts
without a script error. Exit 3 when no headless browser is available (then nothing was tested)."""
import sys, os, json, threading, http.server, socketserver, functools
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try:
    from playwright.sync_api import sync_playwright
except Exception as e:
    print(json.dumps({'ok': False, 'tested': False, 'why': 'playwright is not installed'})); sys.exit(3)
SLUGS = {'main': 'Daniel S. Finn', 'work': 'Sibling Rivalry', '11': 'REACH ME', 'project': 'HP', '4': 'HP Omen', '5': 'Allstate', '6': 'Expedia', '7': 'Nike', '9': 'Verizon', '8': 'Google'}
STUB = b'<!doctype html><html><head><title>old</title><style>*{box-sizing:border-box}a{color:red}</style></head><body><div id="old">old page</div><script src="/dsf.js"></script></body></html>'
class H(http.server.SimpleHTTPRequestHandler):
    def do_GET(s):
        p = s.path.split('?')[0]
        if p == '/dsf.js' or p.startswith('/media/'): return super().do_GET()
        s.send_response(200); s.send_header('Content-Type', 'text/html'); s.send_header('Content-Length', str(len(STUB))); s.end_headers(); s.wfile.write(STUB)
    def log_message(s, *a): pass
socketserver.TCPServer.allow_reuse_address = True
srv = socketserver.TCPServer(('127.0.0.1', 0), functools.partial(H, directory=R)); port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
out = {'ok': True, 'tested': True, 'pages': {}}
try:
    with sync_playwright() as pw:
        b = pw.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        for slug, expect in SLUGS.items():
            pg = b.new_page(viewport={'width': 1440, 'height': 900}); errs = []
            pg.on('pageerror', lambda e, errs=errs: errs.append(str(e)[:300]))
            pg.route('**/*', lambda r: r.continue_() if '127.0.0.1' in r.request.url else r.abort())
            pg.goto('http://127.0.0.1:%d/%s/' % (port, slug)); pg.wait_for_timeout(1800)
            text = pg.evaluate("() => { const d = document.getElementById('dsf'); return d ? d.innerText : null }")
            res = 'ok'
            if text is None: res = 'the site did not mount'
            elif len(text.strip()) < 20: res = 'the page is empty'
            elif '{{' in text: res = 'an unfilled {{ }} placeholder is showing'
            elif errs: res = 'script error: ' + errs[0]
            elif expect.lower() not in text.lower(): res = 'expected text %r is missing (fine if you removed it on purpose)' % expect
            out['pages'][slug] = res
            if res != 'ok' and 'fine if' not in res: out['ok'] = False
            pg.close()
        b.close()
except Exception as e:
    print(json.dumps({'ok': False, 'tested': False, 'why': 'browser could not start: ' + type(e).__name__})); sys.exit(3)
print(json.dumps(out, indent=1)); sys.exit(0 if out['ok'] else 1)
