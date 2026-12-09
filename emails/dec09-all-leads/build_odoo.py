# Odoo-ready bodies for the dec09 all-leads set (same fixes as the 3 Dec drafts #2-#6, tested 3 Dec):
#  - body = <style>...</style> + <body>...</body> (Odoo keeps no <head>)
#  - drop the Google Fonts @import (Odoo half-strips it into visible junk)
#  - drop our hidden preheader (Odoo's own `preview` field injects one)
#  - logo link gets hidden text "TechNext" so the plain-text part reads "TechNext [1]", not "None [1]"
# Output: odoo/NN-*.html + odoo/manifest.json (slug, subject, preview, seg, send) read by the Odoo loader in the browser.
# Usage: python build_odoo.py   (run after build_dec09.py)
import html, json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_dec09 as B  # noqa: E402  (rebuilds nothing on import; E holds the per-email data)

OUT = HERE / 'odoo'
OUT.mkdir(exist_ok=True)


def plain(t):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', t))).strip()


man = []
for f in sorted(HERE.glob('[01][0-9]-technext-email-*.html')):
    s = f.read_text(encoding='utf-8')
    style = re.search(r'<style>(.*?)</style>', s, re.S).group(1)
    style = re.sub(r"\s*@import url\([^)]*\);", '', style)
    body = re.search(r'<body[^>]*>(.*)</body>', s, re.S).group(1)
    body, n = re.subn(r'\s*<div style="display:none;max-height:0;[^"]*">.*?</div>', '', body, count=1, flags=re.S)
    assert n == 1, f.name
    body, n = re.subn(r'<a href="(https://technext\.asia/)"><img ([^>]*logo-blue-on-white[^>]*)></a>',
                      r'<a href="\1" style="text-decoration:none;font-size:0;line-height:0;color:#FFFFFF;">TechNext<img \2></a>', body, count=1)
    assert n == 1, f.name
    assert '@import' not in style and 'display:none;max-height:0' not in body
    for need in ('/unsubscribe_from_list', '/view', 't-out="'):
        assert need in body, (f.name, need)
    out = f'<style>{style}</style>\n\n\n\n<body>{body}</body>'
    (OUT / f.name).write_text(out, encoding='utf-8')
    d = B.E[f.name[:-5]]
    man.append({'file': f.name, 'num': f.name[:2], 'subject': plain(d['subject']), 'preview': plain(d['pre']),
                'seg': plain(d['seg']), 'send': plain(d['send'])})
(OUT / 'manifest.json').write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding='utf-8')
print(len(man), 'odoo bodies ->', OUT)
for m in man:
    print(m['num'], len(m['preview']), m['subject'])
