# Email header banners for the 9 Dec all-leads set. TechNext site hero language (white UI windows, Sample data, light grid,
# brand blue), no people (owner 13 Nov). v2 (owner 9 Dec 'make it dynamic, show nexi peeping'): 3D camera tilt, rack-focus ghost
# windows, Nexi peeking in from an edge with one reaction per email (nexi-character marks). 640x280 CSS, rendered 2x -> assets/banners/dec09/NN-*.jpg.
# Usage: python build_banners.py  (writes html/*.html, then renders with headless Chrome + converts to JPG)
import pathlib, re, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUT = ROOT / 'assets/banners/dec09'
SRC = HERE / 'html'
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'

g = re.search(r'(<g transform=.*?</g>)', (ROOT / 'assets/technext-bimi.svg').read_text(encoding='utf-8'), re.S).group(1)
PLANE = f'<svg viewBox="96 120 330 300" width="34" height="34" aria-hidden="true">{g}</svg>'


def ico(name, c='#3167CA', s=14):
    paths = {
        'check': '<path d="M4 10.5l4 4 8-9"/>',
        'x': '<path d="M5 5l10 10M15 5L5 15"/>',
        'lock': '<rect x="4" y="9" width="12" height="8" rx="2"/><path d="M7 9V6.5a3 3 0 016 0V9"/>',
        'doc': '<path d="M5 2.5h7l3.5 3.5v11.5H5z"/><path d="M12 2.5V6h3.5M7.5 10h5M7.5 13h5"/>',
        'cal': '<rect x="3" y="4.5" width="14" height="12.5" rx="2"/><path d="M3 8.5h14M7 2.5v4M13 2.5v4"/>',
        'arrow': '<path d="M3 10h13M11.5 5.5L16 10l-4.5 4.5"/>',
        'ear': '<path d="M6 13.5c0 2 1.3 3.5 3.2 3.5 1.6 0 2.3-1 2.8-2.3.6-1.5 3-2.6 3-6.2A5.1 5.1 0 0010 3.5 5.2 5.2 0 004.8 8.6"/><path d="M8.2 9a2 2 0 013.8-.3"/>',
        'bulb': '<path d="M7.5 14.5h5M8.5 17h3M10 2.8a5 5 0 00-3 9c.6.5 1 1.2 1 2h4c0-.8.4-1.5 1-2a5 5 0 00-3-9z"/>',
        'gear': '<circle cx="10" cy="10" r="2.6"/><path d="M10 2.5v2.2M10 15.3v2.2M2.5 10h2.2M15.3 10h2.2M4.7 4.7l1.6 1.6M13.7 13.7l1.6 1.6M4.7 15.3l1.6-1.6M13.7 6.3l1.6-1.6"/>',
        'shield': '<path d="M10 2.5l6 2.5v4.8c0 3.8-2.6 6.4-6 7.7-3.4-1.3-6-3.9-6-7.7V5z"/><path d="M7.3 10l2 2 3.6-3.8"/>',
        'mail': '<rect x="2.5" y="4.5" width="15" height="11" rx="2"/><path d="M3 5.5l7 5.5 7-5.5"/>',
    }
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 20 20" fill="none" stroke="{c}" stroke-width="1.9" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true" style="flex:none">{paths[name]}</svg>')


CSS = '''
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=block');
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:640px;height:280px;overflow:hidden;background:#F5F8FD}
body{font-family:Inter,Arial,sans-serif;color:#1F1F3D;-webkit-font-smoothing:antialiased}
.st{position:relative;width:640px;height:280px;overflow:hidden;background:linear-gradient(180deg,#F5F8FD 0%,#ECF2FC 100%)}
.grid{position:absolute;inset:0;background-image:linear-gradient(#DCE6F7 1px,transparent 1px),linear-gradient(90deg,#DCE6F7 1px,transparent 1px);
 background-size:28px 28px;-webkit-mask-image:radial-gradient(ellipse 75% 90% at 62% 38%,#000 25%,transparent 78%)}
.glow{position:absolute;width:460px;height:460px;border-radius:50%;background:radial-gradient(circle,rgba(111,160,245,.30),transparent 62%);right:-120px;top:-180px}
.net{position:absolute;right:0;top:0}
.w{position:absolute;background:#fff;border:1px solid #E3E7F0;border-radius:14px;overflow:hidden;
 box-shadow:0 22px 40px -22px rgba(30,70,145,.55),0 3px 8px -2px rgba(31,31,61,.07)}
.bar{display:flex;align-items:center;gap:5px;height:28px;padding:0 12px;background:#FAF9FB;border-bottom:1px solid #ECEAF0;font:600 10.5px Inter;white-space:nowrap}
.bar i{width:7px;height:7px;border-radius:50%;display:inline-block;flex:none}.bar i:nth-child(1){background:#FF5F57}.bar i:nth-child(2){background:#FEBC2E}.bar i:nth-child(3){background:#28C840}
.bar b{margin-left:6px;font-weight:600}.bar s{margin-left:auto;text-decoration:none;font:600 8px Inter;letter-spacing:.9px;color:#8888A0;text-transform:uppercase}
.r{display:flex;align-items:center;gap:8px;padding:0 12px;height:30px;border-bottom:1px solid #F1EFF4;font:500 11px Inter;white-space:nowrap}
.r:last-child{border-bottom:0}.r .v{margin-left:auto;color:#4C4C63;font-variant-numeric:tabular-nums}
.p{display:inline-flex;align-items:center;gap:4px;padding:3px 8px;border-radius:999px;font:600 9.5px Inter;white-space:nowrap}
.ok{background:#E6F4EC;color:#137A4A}.bl{background:#EAF0FB;color:#1E4691}.am{background:#FDF0D9;color:#8A5600}.rd{background:#FCEAE8;color:#B4321F}.mu{background:#F1F0F3;color:#4C4C63}
.h{font-family:'Plus Jakarta Sans',Arial,sans-serif;font-weight:800;letter-spacing:-.3px}
.k{font:600 8.5px Inter;letter-spacing:1px;text-transform:uppercase;color:#8888A0}
.num{font-variant-numeric:tabular-nums}
.nx{position:absolute;width:auto;filter:drop-shadow(0 14px 18px rgba(30,70,145,.28))}
.glow2{position:absolute;width:360px;height:360px;border-radius:50%;background:radial-gradient(circle,rgba(49,103,202,.16),transparent 65%);left:-140px;bottom:-200px}
'''

NET = ('<svg class="net" width="250" height="150" viewBox="0 0 250 150" aria-hidden="true"><g stroke="#B9CDF0" stroke-width="1" fill="none" opacity=".8">'
       '<path d="M60 20L120 52L190 26L232 70M120 52L150 108L214 120M150 108L92 130"/></g><g fill="#6FA0F5">'
       '<circle cx="60" cy="20" r="2.4"/><circle cx="120" cy="52" r="3"/><circle cx="190" cy="26" r="2.4"/><circle cx="232" cy="70" r="2.2"/>'
       '<circle cx="150" cy="108" r="2.6"/><circle cx="214" cy="120" r="2.2"/><circle cx="92" cy="130" r="2"/></g></svg>')


def win(x, y, w, h, title, body, sample=True, extra=''):
    return (f'<div class="w" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}"><div class="bar"><i></i><i></i><i></i><b>{title}</b>'
            + ('<s>Sample data</s>' if sample else '') + f'</div>{body}</div>')


def rows(items):
    return ''.join(f'<div class="r">{a}<span class="v">{b}</span></div>' for a, b in items)


B = {}
NXDIR = HERE / 'nexi'


def nx(pose, left, top, h, rot=0, z=1, extra=''):
    """Nexi peeking in. Poses are the HD 3D renders (trimmed, 600 px tall); never mirrored (her chest logo would flip)."""
    return (f'<img class="nx" src="{(NXDIR / f"nexi-{pose}.png").as_uri()}" alt="" style="left:{left}px;top:{top}px;height:{h}px;'
            f'transform:rotate({rot}deg);z-index:{z};{extra}">')


def mark(kind, x, y, s=26, rot=0):
    """Reaction marks from the Nexi element grammar: ? confused, ! shock, sweat, vein (annoyed), stars, hearts, dots, idea."""
    st = f'position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;transform:rotate({rot}deg);z-index:5;overflow:visible'
    if kind in ('q', 'ex'):
        t, c = ('?', '#3167CA') if kind == 'q' else ('!', '#D93A30')
        return (f'<div style="{st};font:800 {s}px/1 \'Plus Jakarta Sans\',Arial;color:{c};'
                f'text-shadow:0 0 0 #fff,2px 2px 0 #fff,-2px -2px 0 #fff,2px -2px 0 #fff,-2px 2px 0 #fff">{t}</div>')
    svg = {
        'sweat': '<path d="M12 2C9 8 6 11 6 15a6 6 0 0012 0c0-4-3-7-6-13z" fill="#6FA0F5" stroke="#fff" stroke-width="1.5"/><path d="M9.5 14.5a2.5 2.5 0 002 2.5" stroke="#fff" stroke-width="1.4" fill="none" stroke-linecap="round"/>',
        'vein': '<g stroke="#D93A30" stroke-width="2.6" fill="none" stroke-linecap="round"><path d="M4 9c3 0 5-2 5-5"/><path d="M15 4c0 3 2 5 5 5"/><path d="M20 15c-3 0-5 2-5 5"/><path d="M9 20c0-3-2-5-5-5"/></g>',
        'star': '<path d="M12 1.5c.9 5.4 3.6 8.1 9 9-5.4.9-8.1 3.6-9 9-.9-5.4-3.6-8.1-9-9 5.4-.9 8.1-3.6 9-9z" fill="#FFD23F" stroke="#fff" stroke-width="1.2"/>',
        'heart': '<path d="M12 21s-8-5.2-8-11a4.5 4.5 0 018-2.8A4.5 4.5 0 0120 10c0 5.8-8 11-8 11z" fill="#FF6B9A" stroke="#fff" stroke-width="1.5"/>',
        'dots': '<g fill="#3167CA"><circle cx="5" cy="14" r="2.4"/><circle cx="12" cy="14" r="2.4"/><circle cx="19" cy="14" r="2.4"/></g>',
        'idea': '<g stroke="#E0A800" stroke-width="2" stroke-linecap="round"><path d="M12 1.5v2.5M3.5 5l1.8 1.8M20.5 5l-1.8 1.8M1.5 12.5H4M20 12.5h2.5"/></g><path d="M12 6a6 6 0 00-3.6 10.8c.6.5 1 1.2 1 2h5.2c0-.8.4-1.5 1-2A6 6 0 0012 6z" fill="#FFD23F" stroke="#fff" stroke-width="1.2"/><path d="M9.8 21.5h4.4" stroke="#8A6A00" stroke-width="1.8" stroke-linecap="round"/>',
    }[kind]
    return f'<svg style="{st}" viewBox="0 0 24 24" aria-hidden="true">{svg}</svg>'


def tilt(ry=0, rx=0, origin='center'):
    return f'transform:perspective(900px) rotateY({ry}deg) rotateX({rx}deg);transform-origin:{origin};'


def ghost(x, y, w, h, title, items):
    """Out-of-focus background window (rack focus): same UI language, blurred, so the hero layer reads first."""
    return win(x, y, w, h, title, rows([(a, '') for a in items]), sample=False, extra='filter:blur(2.6px);opacity:.55;z-index:0;')


def arrow(x, y, w=40):
    return (f'<svg style="position:absolute;left:{x}px;top:{y}px;z-index:2" width="{w}" height="24"><path d="M2 12h{w - 8}M{w - 13} 6l7 6-7 6" fill="none" '
            'stroke="#3167CA" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>')


# 01 e-invoicing coverage: three yes/no questions feed one result; Nexi peeks in from the left, thinking ("?") like the reader.
# Deadline mentioned as plain text only (owner 3 Dec: no big 31 DEC props).
def q(n, t, yes, y, x=26):
    a, b = ('p bl', 'p mu') if yes else ('p mu', 'p bl')
    return (f'<div class="w" style="left:{x}px;top:{y}px;width:254px;height:50px;display:flex;align-items:center;gap:10px;padding:0 12px;border-radius:12px;z-index:2">'
            f'<span class="h" style="width:24px;height:24px;border-radius:50%;background:#EAF0FB;color:#3167CA;display:flex;align-items:center;justify-content:center;font-size:11px">{n}</span>'
            f'<span style="font:600 11.5px Inter;flex:1">{t}</span><span class="{a}">Yes</span><span class="{b}">No</span></div>')
B['01-technext-email-eis-coverage-check'] = dict(alt='E-invoicing check: three yes or no questions lead to the result, covered as a CAS or CBA user, deadline 31 December 2026, with Nexi thinking', html=
    nx('think', -46, 74, 196, 6, 1)
    + mark('q', 26, 40, 32, -12) + mark('q', 58, 26, 20, 10)
    + '<svg style="position:absolute;left:87px;top:60px;z-index:1" width="4" height="150"><line x1="2" y1="0" x2="2" y2="150" stroke="#B9CDF0" stroke-width="2" stroke-dasharray="3 4"/></svg>'
    + q(1, 'CAS or CBA user?', True, 38, 56) + q(2, 'Large taxpayer?', False, 116, 68) + q(3, 'Selling online?', False, 194, 80)
    + arrow(340, 128, 34)
    + win(382, 40, 232, 200, 'E-invoicing check',
          '<div style="padding:12px 14px 2px"><div class="k">Result</div><div class="h" style="font-size:26px;margin:4px 0 6px">Covered</div></div>'
          + rows([('Group', 'CAS or CBA user'), ('Deadline', '<span class="num">31 Dec 2026</span>')])
          + '<div style="padding:10px 12px"><span class="p bl">Set up your system</span></div>', extra=tilt(-14, 2, 'left center') + 'z-index:2;'))

# 02 PDF vs system invoice; Nexi shocked at the fake e-invoice (the mess), peeking from the left behind it
B['02-technext-email-pdf-is-not-an-einvoice'] = dict(alt='A PDF invoice next to a numbered, posted and locked system invoice, with Nexi shocked at the PDF', html=
    nx('wow', -52, 74, 210, 8, 1)
    + '<div class="w" style="left:92px;top:44px;width:206px;height:200px;filter:saturate(.15);z-index:2;' + tilt(22, 0, 'left center') + '">'
    '<div class="bar"><span class="p mu" style="padding:2px 6px">PDF</span><b>invoice_final.pdf</b></div>'
    '<div style="padding:12px 14px"><div class="h" style="font-size:14px;color:#4C4C63;letter-spacing:1px">INVOICE</div>'
    '<div style="font:500 10px/1.7 Inter;color:#8888A0;margin-top:6px">No. typed by hand<br>Bill to: Mabuhay Foods<br>Total: PHP 56,000.00</div></div>'
    '<div style="position:absolute;left:12px;bottom:12px"><span class="p rd">' + ico('x', '#B4321F', 11) + 'Not an e-invoice</span></div></div>'
    + mark('ex', 60, 26, 34, -12) + mark('ex', 82, 18, 26, 6) + mark('sweat', 30, 64, 20)
    + win(276, 22, 334, 232, 'Sales invoice', rows([('Invoice no.', '<b class="num" style="color:#1F1F3D">SI-0001-000245</b>'), ('Branch', '001 Makati'),
                                                     ('Customer', 'Mabuhay Foods Inc.'), ('Total', '<span class="num">PHP 56,000.00</span>'), ('VAT 12%', '<span class="num">PHP 6,000.00</span>')])
          + '<div style="display:flex;gap:6px;padding:10px 12px"><span class="p ok">' + ico('check', '#137A4A', 11) + 'Posted</span>'
          '<span class="p bl">' + ico('lock', '#1E4691', 11) + 'Locked</span><span class="p mu">Series per branch</span></div>', extra=tilt(-8, 2, 'right center') + 'z-index:3;box-shadow:-18px 30px 50px -24px rgba(30,70,145,.55);'))

# 03 one BIR CAS set-up -> four BIR reports. Source = the month's sales invoices, supplier bills and payments (2307 comes from what
# you pay suppliers, SAWT from the 2307s your customers give you, so one sales invoice alone cannot feed them). Nexi celebrates (stars).
def rep(t, x, y):
    return (f'<div class="w" style="left:{x}px;top:{y}px;width:228px;height:46px;display:flex;align-items:center;gap:10px;padding:0 12px;border-radius:12px;z-index:2">'
            + ico('doc', '#3167CA', 16) + f'<span style="font:600 11.5px Inter;flex:1;white-space:nowrap">{t}</span><span class="p ok">' + ico('check', '#137A4A', 10) + 'Printed</span></div>')
B['03-technext-email-cas-reports-from-one-setup'] = dict(alt='One BIR CAS set-up: the month of posted sales invoices, supplier bills and payments prints the books of accounts, BIR Form 2307, SLSP and SAWT, with Nexi cheering', html=
    win(18, 60, 252, 164, 'Posted this month', rows([('Sales invoices', '<span class="num">318</span>'), ('Supplier bills', '<span class="num">96</span>'), ('Payments', '<span class="num">204</span>')])
        + '<div style="padding:9px 12px"><span class="p ok">' + ico('check', '#137A4A', 10) + 'All posted</span></div>', extra=tilt(16, 0, 'left center') + 'z-index:2;')
    + '<svg style="position:absolute;left:268px;top:0;z-index:1" width="50" height="280" fill="none" stroke="#6FA0F5" stroke-width="1.8">'
      '<path d="M2 141C26 141 26 45 48 45"/><path d="M2 141C26 141 26 109 48 109"/><path d="M2 141C26 141 26 173 48 173"/><path d="M2 141C26 141 26 237 48 237"/>'
      '<circle cx="3" cy="141" r="4" fill="#3167CA" stroke="none"/></svg>'
    + rep('Books of accounts', 316, 22) + rep('BIR Form 2307', 322, 86) + rep('SLSP', 328, 150) + rep('SAWT', 334, 214)
    + nx('celebrate', 500, 66, 196, -10, 1)
    + mark('star', 600, 26, 22) + mark('star', 626, 60, 14, 20) + mark('star', 580, 50, 12))

# 04 current software stays, connected; Nexi waves hello from the right
B['04-technext-email-keep-your-current-software'] = dict(alt='Your current software connected to the BIR CAS set-up, nothing replaced, with Nexi waving', html=
    win(20, 62, 238, 164, 'Your software', rows([('Invoices today', '<span class="num">186</span>'), ('Cashiers online', '<span class="num">2</span>'),
                                                   ('Last sync', '<span class="num">10:42</span>')])
          + '<div style="padding:10px 12px"><span class="p mu">Stays as it is</span></div>', extra=tilt(14, 0, 'left center') + 'z-index:2;')
    + '<svg style="position:absolute;left:258px;top:116px;z-index:2" width="66" height="60" fill="none">'
      '<path d="M0 30H66" stroke="#3167CA" stroke-width="2.2" stroke-dasharray="5 5"/>'
      '<rect x="6" y="22" width="14" height="16" rx="3" fill="#3167CA"/><rect x="46" y="22" width="14" height="16" rx="3" fill="#3167CA"/>'
      '<path d="M20 26h5M20 34h5M41 26h5M41 34h5" stroke="#3167CA" stroke-width="2" stroke-linecap="round"/></svg>'
    + '<div style="position:absolute;left:250px;top:158px;z-index:3"><span class="p ok" style="box-shadow:0 6px 14px -6px rgba(19,122,74,.5)">' + ico('check', '#137A4A', 10) + 'Connected</span></div>'
    + nx('hello', 532, 66, 214, -8, 1)
    + win(324, 44, 228, 194, 'BIR CAS set-up', ''.join(f'<div class="r">' + ico('check', '#137A4A', 13) + f'{t}</div>' for t in
          ('Invoices in series', 'Books of accounts', '2307, SLSP, SAWT', 'Audit trail'))
          + '<div style="padding:10px 12px"><span class="p bl">As quick as 5 Days*</span></div>', extra=tilt(-12, 0, 'right center') + 'z-index:2;')
    + mark('star', 606, 30, 16) + mark('star', 586, 48, 10))

# 05 book -> plan -> set-up (matches the email's 3 steps; no dated slot so it never goes stale); Nexi points the way in from the left
B['05-technext-email-what-happens-after-you-book'] = dict(alt='Book a 15 minute talk, get a plan in plain terms, then the BIR CAS set-up as quick as 5 Days*, with Nexi pointing the way', html=
    win(96, 64, 152, 154, 'Book a time',
        '<div style="padding:10px 12px 0;font:700 11px Inter;color:#1F1F3D">Tuesday</div>'
        '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:4px;padding:8px 12px;font:600 9.5px Inter;color:#4C4C63;text-align:center">'
        + ''.join(f'<span class="num" style="padding:6px 0;border-radius:6px;{"background:#3167CA;color:#fff" if t == "10:00" else "background:#F4F6FA"}">{t}</span>' for t in ('09:00', '10:00', '11:00', '14:00', '15:00', '16:00'))
        + '</div><div style="padding:4px 12px"><span class="p bl">' + ico('cal', '#1E4691', 11) + '15 min, online</span></div>', sample=False,
        extra=tilt(18, 0, 'left center') + 'z-index:2;')
    + arrow(252, 128, 26)
    + win(282, 48, 174, 186, 'Your plan', ''.join(f'<div class="r" style="font-size:10.5px">' + ico('check', '#137A4A', 12) + f'{t}</div>' for t in ('Set-up scope', 'What we need from you', "Your accountant's part", 'Your software stays'))
          + '<div style="padding:10px 12px"><span class="p ok">In plain terms</span></div>', sample=False, extra='z-index:2;')
    + arrow(460, 128, 26)
    + win(490, 72, 138, 136, 'Set-up',
          '<div style="padding:16px 12px 0"><div class="k">BIR CAS set-up</div><div style="height:8px;border-radius:8px;background:#EAF0FB;margin:8px 0 6px;overflow:hidden">'
          '<div style="width:100%;height:100%;background:linear-gradient(90deg,#3167CA,#6FA0F5)"></div></div>'
          '<div class="h" style="font-size:15px;margin-top:10px;line-height:1.2">As quick as<br>5 Days*</div></div>', sample=False, extra=tilt(-18, 0, 'right center') + 'z-index:2;')
    + nx('point-right', -78, 104, 200, 6, 3)
    + mark('idea', 52, 76, 30, -8))

# 06 the email's SIX records as a clean-up list (4 clean, 2 to fix) + a zoomed customer record missing its TIN;
# Nexi peeks from behind that record, sighing at the mess (sweat + small vein), never at the reader.
CL = (('Customer TINs and names', 'am', 'To fix'), ('Customer addresses', 'am', 'To fix'), ('Invoice series per branch', 'ok', 'Clean'),
      ('Chart of accounts', 'ok', 'Clean'), ('Opening balances', 'ok', 'Clean'), ('Products and VAT', 'ok', 'Clean'))
B['06-technext-email-clean-six-records'] = dict(alt='Six records to clean before the BIR CAS set-up: four clean, two to fix, and a customer record missing its TIN, with Nexi sighing at the mess', html=
    win(18, 24, 300, 232, 'Clean-up list', ''.join(
        f'<div class="r" style="height:29px;{"background:#FFF8EC" if k == "am" else ""}"><span class="h" style="color:#3167CA;width:12px">{i}</span>'
        f'<span style="flex:1;font-weight:600">{t}</span><span class="p {k}">{s}</span></div>' for i, (t, k, s) in enumerate(CL, 1))
        + '<div style="padding:9px 12px;display:flex;align-items:center;gap:8px"><div style="flex:1;height:6px;border-radius:6px;background:#EAF0FB;overflow:hidden">'
          '<div style="width:67%;height:100%;background:#3167CA"></div></div><span style="font:600 10px Inter;color:#4C4C63">4 of 6 clean</span></div>',
        extra=tilt(14, 0, 'left center') + 'z-index:2;')
    + nx('shrug', 476, 58, 204, -4, 1)
    + win(334, 64, 196, 152, 'Customer', rows([('Name', 'Mabuhay Foods Inc.'), ('TIN', '<b style="color:#B4321F">Missing</b>'), ('Address', 'Pasig City')])
          + '<div style="padding:10px 12px"><span class="p am">Fix before 31 Dec</span></div>', extra=tilt(-12, 2, 'right center') + 'z-index:3;box-shadow:0 30px 50px -24px rgba(30,70,145,.6);')
    + mark('sweat', 600, 52, 22) + mark('vein', 620, 30, 20))

# 07 three e-invoicing providers on the email's SIX questions; Nexi side-eyes them from behind Provider C ("...")
def prov(x, y, name, marks, best=False, ex=''):
    items = ('Accredited, RMC 110-2026', 'Connects to your system', 'Fixes rejected invoices', 'Pricing in writing', 'Says where data is stored', 'Year-end support')
    body = ''.join(f'<div class="r" style="font-size:10px;height:25px">' + (ico('check', '#137A4A', 12) if m else ico('x', '#C9C6D0', 12)) + f'<span style="{"" if m else "color:#8888A0"}">{t}</span></div>' for t, m in zip(items, marks))
    tag = '<div style="padding:8px 12px"><span class="p bl">Best fit</span></div>' if best else ''
    return win(x, y, 176, 224 if best else 186, name, body + tag, sample=False, extra=('border:2px solid #3167CA;' if best else '') + ex)
B['07-technext-email-einvoicing-provider-questions'] = dict(alt='Three e-invoicing service providers compared on six questions, one marked best fit, with Nexi side-eyeing them', html=
    '<div style="position:absolute;left:18px;top:24px;z-index:3"><span class="p bl">E-invoicing service providers</span></div>'
    + prov(16, 62, 'Provider A', (1, 1, 0, 0, 1, 0), ex=tilt(20, 0, 'left center') + 'z-index:2;filter:blur(.4px)')
    + nx('turn-left', 466, 46, 212, -4, 1)
    + prov(372, 62, 'Provider C', (1, 0, 1, 0, 0, 1), ex=tilt(-20, 0, 'right center') + 'z-index:2;filter:blur(.4px)')
    + prov(196, 26, 'Provider B', (1, 1, 1, 1, 1, 1), True, ex='z-index:3;box-shadow:0 30px 50px -24px rgba(30,70,145,.7)')
    + mark('dots', 596, 22, 30))

# 08 owner forwards 4 questions; Nexi heart-eyes from behind the phone
B['08-technext-email-owner-four-questions'] = dict(alt='An email with four questions forwarded to the accountant and their reply on a phone, with Nexi in heart eyes', html=
    win(20, 56, 318, 170, 'Fwd: 4 questions for your accountant',
        '<div class="r" style="height:26px;color:#4C4C63">' + ico('mail', '#3167CA', 12) + 'To: Accounting team</div>'
        + ''.join(f'<div class="r" style="height:28px"><span class="h" style="color:#3167CA;width:12px">{i}</span>{t}</div>' for i, t in
                  ((1, 'Covered by the 31 Dec e-invoicing rule?'), (2, 'Can our system issue invoices?'), (3, 'Is our CAS or CBA current?'), (4, 'What do you need from me?'))),
        sample=False, extra=tilt(12, 2, 'left center') + 'z-index:2;')
    + nx('love', 536, 64, 206, 10, 1)
    + '<div style="position:absolute;left:376px;top:24px;width:182px;height:300px;border-radius:30px;background:#1F1F3D;padding:9px;z-index:2;'
      'box-shadow:0 26px 40px -20px rgba(30,70,145,.6);transform:rotate(-6deg);transform-origin:center bottom">'
      '<div style="width:100%;height:100%;border-radius:22px;background:#fff;overflow:hidden">'
      '<div style="height:44px;display:flex;align-items:center;gap:8px;padding:0 12px;border-bottom:1px solid #F1EFF4">'
      '<span style="width:24px;height:24px;border-radius:50%;background:#EAF0FB;display:flex;align-items:center;justify-content:center">' + ico('doc', '#3167CA', 12) + '</span>'
      '<span style="font:600 11px Inter">Accountant</span></div>'
      '<div style="padding:10px;display:flex;flex-direction:column;gap:7px;font:500 10px/1.4 Inter">'
      '<span style="align-self:flex-end;max-width:130px;background:#3167CA;color:#fff;padding:7px 9px;border-radius:12px 12px 3px 12px">Can you answer these 4 before 31 Dec?</span>'
      '<span style="align-self:flex-start;max-width:130px;background:#F1F3F8;padding:7px 9px;border-radius:12px 12px 12px 3px">Two I can answer. Two I am not sure.</span>'
      '<span style="align-self:flex-end;max-width:130px;background:#3167CA;color:#fff;padding:7px 9px;border-radius:12px 12px 3px 12px">Let us book 15 min with TechNext together.</span>'
      '</div></div></div>'
    + mark('heart', 600, 40, 22, 12) + mark('heart', 620, 70, 14, -10))

# 09 CBA or CAS toggle; Nexi peeks from behind CBA with an idea
B['09-technext-email-cas-or-cba'] = dict(alt='A toggle between CBA, books only, and CAS, invoices plus books, with Nexi having an idea', html=
    nx('turn-right', -54, 70, 206, 6, 1)
    + '<div style="position:absolute;left:262px;top:18px;width:168px;height:34px;border-radius:999px;background:#fff;border:1px solid #DDE7F8;display:flex;padding:3px;z-index:3;box-shadow:0 10px 20px -12px rgba(30,70,145,.5)">'
    '<span class="h" style="flex:1;display:flex;align-items:center;justify-content:center;font-size:12px;color:#4C4C63">CBA</span>'
    '<span class="h" style="flex:1;display:flex;align-items:center;justify-content:center;font-size:12px;color:#fff;background:#3167CA;border-radius:999px">CAS</span></div>'
    + win(98, 76, 228, 182, 'CBA, books only', rows([('General journal', ''), ('General ledger', ''), ('Sales journal', ''), ('Purchase journal', '')])
          + '<div style="padding:9px 12px"><span class="p mu">Invoices issued elsewhere</span></div>', extra=tilt(18, 0, 'left center') + 'z-index:2;opacity:.9;filter:blur(.3px)')
    + win(352, 64, 264, 200, 'CAS, invoices plus books', rows([('Sales invoice', '<span class="num">SI-0001-000245</span>'), ('Books of accounts', ''), ('2307, SLSP, SAWT', ''), ('Audit trail', '')])
          + '<div style="padding:9px 12px"><span class="p bl">One system</span></div>', extra='border:2px solid #3167CA;z-index:3;' + tilt(-8, 0, 'right center'))
    + mark('idea', 64, 40, 32, 10))

# 10 how we work loop + track record; Nexi claps in from the left
def node(x, y, icon, t):
    return (f'<div class="w" style="left:{x}px;top:{y}px;height:32px;display:flex;align-items:center;gap:6px;padding:0 11px;border-radius:999px;overflow:visible;z-index:2">'
            + ico(icon, '#3167CA', 13) + f'<span style="font:600 11px Inter">{t}</span></div>')
B['10-technext-email-how-we-work'] = dict(alt='Listen, Advise, Implement, Stay around the TechNext mark, with 142 projects, 90+ clients and 25+ countries, and Nexi clapping', html=
    '<svg style="position:absolute;left:128px;top:38px;z-index:1" width="220" height="204" fill="none"><ellipse cx="110" cy="102" rx="98" ry="88" stroke="#B9CDF0" stroke-width="1.6" stroke-dasharray="4 5"/></svg>'
    '<div style="position:absolute;left:206px;top:108px;width:64px;height:64px;border-radius:50%;background:#3167CA;display:flex;align-items:center;justify-content:center;z-index:2;box-shadow:0 16px 30px -12px rgba(49,103,202,.7)">' + PLANE + '</div>'
    + '<svg style="position:absolute;left:0;top:0;z-index:1" width="640" height="280" fill="none" stroke="#6FA0F5" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
    + ''.join(f'<path transform="translate({x} {y}) rotate({r})" d="M-4 -5L2 0L-4 5"/>' for x, y, r in ((307, 78, 42), (307, 202, 138), (169, 202, 222), (169, 78, 318))) + '</svg>'
    + node(200, 26, 'ear', 'Listen') + node(310, 122, 'bulb', 'Advise') + node(188, 226, 'gear', 'Implement') + node(110, 122, 'shield', 'Stay')
    + nx('clap', -40, 84, 196, 8, 3)
    + win(398, 36, 216, 208, 'Track record', ''.join(f'<div class="r" style="height:55px"><span class="h num" style="font-size:24px;color:#1E4691;width:62px">{n}</span>'
                                                       f'<span style="color:#4C4C63">{t}</span></div>' for n, t in (('142', 'projects delivered'), ('90+', 'enterprise clients'), ('25+', 'countries'))),
          sample=False, extra=tilt(-14, 2, 'right center') + 'z-index:2;')
    + mark('star', 70, 66, 18) + mark('star', 92, 90, 12, 20) + mark('star', 48, 96, 10))

# 13 January 2027 calendar + clean opening balances; Nexi jumps up from behind the balances (1 Jan 2027 is a Friday)
cells = [''] * 5 + [str(d) for d in range(1, 32)]
cal = ''.join(f'<span style="height:20px;display:flex;align-items:center;justify-content:center;border-radius:6px;'
              + ('background:#3167CA;color:#fff;font-weight:700' if c == '1' else 'color:#4C4C63') + f'">{c}</span>' for c in cells)
B['13-technext-email-start-2027-clean-books'] = dict(alt='January 2027 calendar with the first highlighted next to reconciled opening balances, with Nexi jumping for joy', html=
    win(24, 38, 240, 204, 'January 2027',
        '<div style="display:grid;grid-template-columns:repeat(7,1fr);gap:3px;padding:10px 12px 0;font:600 8.5px Inter;color:#8888A0;text-align:center">'
        + ''.join(f'<span>{d}</span>' for d in 'SMTWTFS') + '</div>'
        '<div class="num" style="display:grid;grid-template-columns:repeat(7,1fr);gap:3px;padding:6px 12px;font:500 10px Inter">' + cal + '</div>', sample=False,
        extra=tilt(16, 0, 'left center') + 'z-index:2;')
    + nx('jump', 492, 40, 214, 8, 1)
    + win(280, 46, 264, 196, 'Opening balances, 1 Jan', rows([(n, '<span class="p ok">Reconciled</span>') for n in ('Cash in bank', 'Receivables', 'Payables', 'Output VAT')])
          + '<div style="padding:9px 12px"><span class="p bl">Books start clean</span></div>', extra=tilt(-10, 0, 'right center') + 'z-index:2;')
    + mark('star', 600, 20, 22) + mark('star', 576, 34, 14, 15) + mark('star', 624, 52, 12) + mark('heart', 556, 22, 14, -12))


# ---- Nexi placement pass (owner 9 Dec: "nexi are too much in the corner") ----
# Every banner: the UI layer is wrapped in one stage (scaled/shifted to free a lane), and Nexi is re-placed with her WHOLE head
# inside the frame (head centre 72 px from the left or right edge), peeking from behind the stage. Marks follow her head.
import re as _re
_NXRE = _re.compile(r'<img class="nx"[^>]*>')
_MKRE = _re.compile(r'<(div|svg) style="position:absolute;left:[^"]*?z-index:5;overflow:visible[^>]*>.*?</\1>', _re.S)
POSE = {'think': (.722, .56), 'wow': (.668, .50), 'celebrate': (1.020, .50), 'hello': (.830, .50), 'point-right': (.978, .36),
        'shrug': (1.093, .52), 'turn-left': (1.050, .49), 'love': (.647, .53), 'turn-right': (1.048, .52), 'clap': (.668, .50),
        'jump': (.877, .50)}
# slug prefix: pose, side, (content min x, content max x), marks relative to head centre/top (kind, dx, dy, size, rot)
NXP = {
    '01': ('think', 'L', (56, 614), [('q', -14, -40, 30, -12), ('q', 20, -50, 18, 10)]),
    '02': ('wow', 'L', (92, 610), [('ex', -24, -44, 30, -12), ('ex', 2, -50, 22, 6), ('sweat', 40, -18, 18)]),
    '03': ('celebrate', 'R', (18, 562), [('star', 26, -40, 22), ('star', 50, -12, 14, 20), ('star', -12, -26, 12)]),
    '04': ('hello', 'R', (20, 552), [('star', 30, -36, 16), ('star', 8, -18, 10)]),
    '05': ('point-right', 'L', (96, 628), [('idea', -14, -48, 30, -8)]),
    '06': ('shrug', 'R', (18, 530), [('sweat', 26, -24, 20), ('vein', 46, -44, 20)]),
    '07': ('turn-left', 'R', (16, 548), [('dots', 20, -44, 28)]),
    '08': ('love', 'R', (20, 558), [('heart', 26, -36, 22, 12), ('heart', 50, -10, 14, -10)]),
    '09': ('turn-right', 'L', (98, 616), [('idea', -12, -50, 30, 10)]),
    '10': ('clap', 'L', (110, 614), [('star', 18, -36, 18), ('star', 42, -14, 12, 20), ('star', -24, -16, 10)]),
    '13': ('jump', 'R', (24, 544), [('star', 26, -44, 22), ('star', 2, -30, 14, 15), ('star', 50, -14, 12), ('heart', -26, -38, 14, -12)]),
}
NH, NTOP, HCX = 176, 74, 68          # Nexi height, top, head centre distance from the edge
ZONE = {'L': (116, 628), 'R': (12, 524)}  # where the stage must fit (leaves Nexi's head clear)
for _slug, _d in B.items():
    pose, side, (x0, x1), marks = NXP[_slug[:2]]
    content = _MKRE.sub('', _NXRE.sub('', _d['html']))
    z0, z1 = ZONE[side]
    sc = min(1.0, (z1 - z0) / (x1 - x0))
    tx = (z0 - x0 * sc) if side == 'L' else (z1 - x1 * sc)
    stage = (f'<div style="position:absolute;left:0;top:0;width:640px;height:280px;z-index:2;transform:translateX({tx:.1f}px) scale({sc:.3f});'
             f'transform-origin:0 50%">{content}</div>')
    ratio, cxf = POSE[pose]
    w = NH * ratio
    hc = HCX if side == 'L' else 640 - HCX
    left = hc - cxf * w
    rot = 5 if side == 'L' else -5
    nexi = nx(pose, round(left), NTOP, NH, rot, 1)
    mk = ''.join(mark(m[0], round(hc + m[1] - m[3] / 2), NTOP + m[2], m[3], *(m[4:] or [0])) for m in marks)
    _d['html'] = nexi + stage + mk


def page(inner):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="st"><div class="grid"></div><div class="glow"></div><div class="glow2"></div>{NET}{inner}</div></body></html>'


if __name__ == '__main__':
    SRC.mkdir(parents=True, exist_ok=True); OUT.mkdir(parents=True, exist_ok=True)
    only = sys.argv[1:]
    for slug, b in B.items():
        if only and slug[:2] not in only:
            continue
        f = SRC / f'{slug}.html'
        f.write_text(page(b['html']), encoding='utf-8')
        png = SRC / f'{slug}.png'
        subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=2',
                        f'--user-data-dir={HERE / ".chp"}', '--window-size=640,280', '--virtual-time-budget=4000',
                        f'--screenshot={png}', f.as_uri()], check=True, capture_output=True)
        jpg = OUT / f'{slug}-banner.jpg'
        subprocess.run(['magick', str(png), '-strip', '-quality', '86', '-sampling-factor', '4:2:0', str(jpg)], check=True)
        print(slug, png.stat().st_size // 1024, 'KB png ->', jpg.stat().st_size // 1024, 'KB jpg')
