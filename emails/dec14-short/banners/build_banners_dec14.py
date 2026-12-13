# Header banners for the SHORT all-leads drip (owner 14 Dec 2026: "redraw banners" to match the service + value copy).
# Redraws 02-09 only; 10 (Listen/Advise/Implement/Stay + track record) and 13 (January 2027 clean books) already match the
# short copy and keep their 9 Dec banners. Same visual language as ../../dec09-all-leads/banners/build_banners.py
# (white UI windows, Sample data, light grid, brand blue, Nexi peeking with one reaction), but each scene now shows the
# CLIENT OUTCOME of the email, not BIR rules. 640x280 CSS, 2x -> assets/banners/dec14/NN-*-banner.jpg.
# Usage: python build_banners_dec14.py [02 03 ...]
import pathlib, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'dec09-all-leads' / 'banners'))
import build_banners as BB  # noqa: E402  (helpers: win, rows, nx, mark, ico, tilt, arrow, page, POSE)

ROOT = HERE.parents[2]
OUT = ROOT / 'assets/banners/dec14'
SRC = HERE / 'html'
win, rows, ico, tilt, arrow, mark, nx = BB.win, BB.rows, BB.ico, BB.tilt, BB.arrow, BB.mark, BB.nx
OK = lambda t: f'<span class="p ok">{ico("check", "#137A4A", 10)}{t}</span>'
BL = lambda t: f'<span class="p bl">{t}</span>'
MU = lambda t: f'<span class="p mu">{t}</span>'
RD = lambda t: f'<span class="p rd">{t}</span>'


def badge(n, s=22):
    return (f'<span class="h" style="width:{s}px;height:{s}px;border-radius:50%;background:#EAF0FB;color:#3167CA;display:inline-flex;'
            f'align-items:center;justify-content:center;font-size:11px;flex:none">{n}</span>')


def tall(items, h=46):
    """Two-line rows: bold label over a muted line, with an optional pill on the right."""
    return ''.join(f'<div class="r" style="height:{h}px">{lead}<span style="display:flex;flex-direction:column;gap:2px;line-height:1.2">'
                   f'<b style="font:600 11.5px Inter">{a}</b><span style="font:500 10px Inter;color:#8888A0">{b}</span></span>'
                   f'<span class="v">{pill}</span></div>' for lead, a, b, pill in items)


B = {}

# 02 invoices right the first time: the pre-send check, then the sent invoice with zero corrections
B['02-technext-email-pdf-is-not-an-einvoice'] = dict(
    alt='Invoice check before sending: next number in the series, customer name and TIN checked, VAT on its own line, then sent with zero corrections, with Nexi impressed',
    html=win(20, 50, 300, 180, 'Invoice check', rows([
        ('Invoice no.', '<span class="num">SI-0001-000245</span>'), ('Series', OK('Next in series')), ('Customer', 'Mabuhay Foods Inc.'),
        ('Name and TIN', OK('Checked')), ('VAT 12%', OK('Own line'))]), extra='z-index:2;')
    + arrow(324, 128, 30)
    + win(360, 70, 200, 140, 'Ready to send',
          '<div style="padding:12px 14px 4px"><div class="k">Status</div><div class="h" style="font-size:19px;margin:3px 0 2px">Right first time</div></div>'
          + rows([('Corrections', '<b class="num">0</b>'), ('Sent to', BL('Customer'))]), sample=False, extra=BB.tilt(-14, 2, 'left center') + 'z-index:3;'))

# 03 month-end without the rebuild: the hand-built spreadsheet is retired; reports print from the records
B['03-technext-email-cas-reports-from-one-setup'] = dict(
    alt='Last month&#39;s close, re-keyed and matched by hand late at night, next to month-end reports printed from your records: books, 2307, SLSP and SAWT, with Nexi celebrating',
    html='<div class="w" style="left:20px;top:56px;width:190px;height:170px;filter:saturate(.1);opacity:.85;z-index:1;' + tilt(16, 0, 'right center') + '">'
    '<div class="bar"><i></i><i></i><i></i><b>Last month&rsquo;s close</b></div>'
    + rows([('Re-key sales', ''), ('Chase supplier bills', ''), ('Match by hand', '')])
    + f'<div style="padding:9px 12px">{RD("Late nights")}</div></div>'
    + arrow(214, 128, 30)
    + win(252, 42, 300, 196, 'Month-end reports', rows([
        ('Books of accounts', OK('Printed')), ('BIR Form 2307', OK('Printed')), ('SLSP', OK('Printed')), ('SAWT', OK('Printed'))])
        + f'<div style="padding:12px">{BL("From the records you keep")}</div>', extra=tilt(-10, 0, 'left center') + 'z-index:3;'))

# 04 keep your software: what stays on the left, what TechNext adds on the right, connected in the middle
B['04-technext-email-keep-your-current-software'] = dict(
    alt='Your software stays, with sales history kept and no retraining, connected to what TechNext adds: invoices in series, books and reports printed, with Nexi waving',
    html=win(20, 62, 228, 156, 'Your software', rows([
        ('Sales history', OK('Kept')), ('Your team', OK('Same tools')), ('Retraining', MU('None')), ('Cashiers online', '<span class="num">2</span>')]),
        extra=tilt(14, 0, 'right center') + 'z-index:2;')
    + '<svg style="position:absolute;left:246px;top:139px;z-index:1" width="90" height="4"><line x1="0" y1="2" x2="90" y2="2" stroke="#3167CA" stroke-width="2" stroke-dasharray="4 4"/></svg>'
    + f'<div style="position:absolute;left:254px;top:128px;z-index:3"><span class="p ok" style="box-shadow:0 4px 10px -4px rgba(19,122,74,.5)">{ico("check", "#137A4A", 10)}Connected</span></div>'
    + win(334, 56, 244, 168, 'Added by TechNext', rows([
        ('Invoices in series', OK('Live')), ('Books and reports', OK('Printed')), ('Month-end', OK('No rebuild'))])
        + f'<div style="padding:12px">{BL("As quick as 5 Days*")}</div>', extra=tilt(-14, 0, 'left center') + 'z-index:3;'))

# 05 15 minutes to a clear plan: the short call, then the three-step plan you leave with
B['05-technext-email-what-happens-after-you-book'] = dict(
    alt='A 15-minute online call leads to a clear plan in three steps: listen, advise, set up as quick as 5 Days*, with your software staying, and Nexi with an idea',
    html=win(100, 66, 150, 140, 'Call', '<div style="padding:12px 14px"><div class="k">Expert adviser</div>'
             '<div class="h num" style="font-size:34px;line-height:1;margin:6px 0 6px;color:#3167CA">15 min</div>'
             f'<div style="font:500 10.5px Inter;color:#4C4C63;margin-bottom:8px">Online, no charge</div>{OK("No slides")}</div>', sample=False,
             extra=tilt(16, 0, 'right center') + 'z-index:2;')
    + arrow(256, 124, 30)
    + win(294, 34, 290, 212, 'Your plan', tall([
        (badge(1), 'Listen', 'How you invoice and report today', ''), (badge(2), 'Advise', 'What fits your business, and why', ''),
        (badge(3), 'Set up', 'As quick as 5 Days*', '')], 48)
        + f'<div style="padding:10px 12px">{OK("Your software stays")}</div>', extra=tilt(-10, 0, 'left center') + 'z-index:3;'))

# 06 clean data, faster set-up: the three records, all clean, and what that buys you
B['06-technext-email-clean-six-records'] = dict(
    alt='Data clean-up of three records, customer names and TINs, invoice series per branch and opening balances, all clean, so set-up can run as quick as 5 Days*, with Nexi presenting',
    html=win(20, 36, 330, 208, 'Data clean-up', tall([
        (badge(1), 'Customer names and TINs', 'Matched to each registration', OK('Clean')),
        (badge(2), 'Invoice series per branch', 'One series each, no gaps', OK('Clean')),
        (badge(3), 'Opening balances', 'Reconciled to last closed month', OK('Clean'))], 46)
        + '<div style="padding:10px 12px 0"><div style="height:6px;border-radius:3px;background:#E6F4EC"><div style="width:100%;height:6px;border-radius:3px;background:#28A96B"></div></div>'
        '<div style="font:600 9.5px Inter;color:#137A4A;margin-top:5px">3 of 3 clean</div></div>', extra='z-index:2;')
    + win(378, 74, 170, 132, 'Set-up', '<div style="padding:12px 14px"><div class="k">Ready to start</div>'
          '<div class="h" style="font-size:22px;margin:4px 0 8px">Faster</div>' + BL('As quick as 5 Days*') + '</div>', sample=False,
          extra=tilt(-14, 2, 'left center') + 'z-index:3;'))

# 07 three questions for any system partner: each answered by a named team
B['07-technext-email-einvoicing-provider-questions'] = dict(
    alt='Three questions for any system partner, who fixes an invoice error, what you connect to, who answers in late December, each answered by our own expert advisers in Taguig City, with Nexi thinking',
    html=win(20, 34, 352, 212, 'Questions for any partner', tall([
        (badge(1), 'Who fixes an invoice error?', 'A named team, not a ticket queue', OK('Named team')),
        (badge(2), 'What do you connect to?', 'Your current software stays', OK('Stays')),
        (badge(3), 'Who answers in late December?', 'Year-end support', OK('Our advisers'))], 56), sample=False, extra='z-index:2;')
    + win(398, 78, 156, 124, 'TechNext', f'<div style="padding:12px 14px"><div style="display:flex;gap:7px;align-items:center">{BB.PLANE.replace("34", "22")}'
          '<b class="h" style="font-size:13px">Expert advisers</b></div><div style="font:500 10.5px Inter;color:#4C4C63;margin:7px 0 9px">Taguig City</div>'
          + BL('Before and after set-up') + '</div>', sample=False, extra=tilt(-14, 2, 'left center') + 'z-index:3;'))

# 08 a back office you do not have to chase: the owner's view is all green, and one message settles it
B['08-technext-email-owner-four-questions'] = dict(
    alt='Owner view for this month: invoices right first time, reports on time, one team to call, and a message from TechNext saying month-end is sorted, with Nexi showing hearts',
    html=win(20, 40, 248, 200, 'Owner view', '<div style="padding:10px 12px 2px" class="k">This month</div>' + tall([
        ('', 'Invoices', 'Fewer corrections', OK('Right first time')), ('', 'Reports', 'Printed, not rebuilt', OK('On time')),
        ('', 'Questions', 'Expert advisers', BL('One team'))], 46), extra='z-index:2;')
    + '<div class="w" style="left:294px;top:58px;width:256px;height:150px;padding:14px;border-radius:16px;z-index:3;' + tilt(-12, 2, 'left center') + '">'
    '<div class="k" style="margin-bottom:6px">You</div><div style="display:inline-block;background:#F1F0F3;border-radius:12px 12px 12px 4px;padding:8px 11px;font:500 11.5px Inter">Are we set for month-end?</div>'
    '<div style="text-align:right;margin-top:12px"><div class="k" style="margin-bottom:6px">TechNext</div>'
    '<div style="display:inline-block;background:#3167CA;color:#fff;border-radius:12px 12px 4px 12px;padding:8px 11px;font:500 11.5px Inter;text-align:left">All sorted. Reports are printed.</div></div></div>')

# 09 one system for invoices and books: two tools copied by hand become one connected system
B['09-technext-email-cas-or-cba'] = dict(
    alt='Invoices in one tool and books in another, copied by hand every week, become one system where each sale flows to your books and reports, kept for five years, with Nexi with an idea',
    html='<div style="filter:saturate(.1);opacity:.85">'
    + win(20, 44, 172, 90, 'Invoicing tool', rows([('Sales invoice', '<span class="num">SI-0245</span>'), ('Books', MU('Not linked'))]), sample=False, extra='z-index:1;')
    + win(20, 150, 172, 90, 'Books', rows([('Sales entry', 'Typed again'), ('Every week', RD('By hand'))]), sample=False, extra='z-index:1;')
    + '</div>' + arrow(198, 128, 30)
    + win(236, 42, 324, 196, 'One system', rows([
        ('Sales invoice', '<span class="num">SI-0001-000245</span>'), ('Books of accounts', OK('Posted')), ('Reports', OK('Printed')),
        ('Records kept', '<span class="num">5 years</span>')]) + f'<div style="padding:12px">{BL("Enter once")}</div>',
        extra=tilt(-10, 0, 'left center') + 'z-index:3;'))

POSE = dict(BB.POSE, present=(1.190, .44))
# pose, side, (content min x, content max x), marks relative to head centre/top (kind, dx, dy, size, rot)
NXP = {
    '02': ('wow', 'R', (20, 560), [('star', 24, -40, 22), ('star', 48, -14, 13, 20), ('star', -14, -28, 11)]),
    '03': ('celebrate', 'R', (20, 552), [('star', 26, -40, 22), ('star', 50, -12, 14, 20), ('star', -12, -26, 12)]),
    '04': ('hello', 'R', (20, 582), [('star', 30, -36, 16), ('star', 8, -18, 10)]),
    '05': ('point-right', 'L', (100, 600), [('idea', -14, -48, 30, -8)]),
    '06': ('present', 'R', (20, 548), [('star', 28, -38, 18), ('star', 6, -22, 11)]),
    '07': ('turn-left', 'R', (20, 554), [('dots', 20, -44, 28)]),
    '08': ('love', 'R', (20, 550), [('heart', 26, -36, 22, 12), ('heart', 50, -10, 14, -10)]),
    '09': ('turn-right', 'L', (20, 600), [('idea', -12, -50, 30, 10)]),
}
for _slug, _d in B.items():
    pose, side, (x0, x1), marks = NXP[_slug[:2]]
    z0, z1 = BB.ZONE[side]
    sc = min(1.0, (z1 - z0) / (x1 - x0))
    tx = (z0 - x0 * sc) if side == 'L' else (z1 - x1 * sc)
    stage = (f'<div style="position:absolute;left:0;top:0;width:640px;height:280px;z-index:2;transform:translateX({tx:.1f}px) scale({sc:.3f});'
             f'transform-origin:0 50%">{_d["html"]}</div>')
    ratio, cxf = POSE[pose]
    w = BB.NH * ratio
    hc = BB.HCX if side == 'L' else 640 - BB.HCX
    nexi = nx(pose, round(hc - cxf * w), BB.NTOP, BB.NH, 5 if side == 'L' else -5, 1)
    mk = ''.join(mark(m[0], round(hc + m[1] - m[3] / 2), BB.NTOP + m[2], m[3], *(m[4:] or [0])) for m in marks)
    _d['html'] = nexi + stage + mk

if __name__ == '__main__':
    SRC.mkdir(parents=True, exist_ok=True); OUT.mkdir(parents=True, exist_ok=True)
    only = sys.argv[1:]
    for slug, b in B.items():
        if only and slug[:2] not in only:
            continue
        f = SRC / f'{slug}.html'
        f.write_text(BB.page(b['html']), encoding='utf-8')
        png = SRC / f'{slug}.png'
        subprocess.run([BB.CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=2',
                        f'--user-data-dir={HERE / ".chp"}', '--window-size=640,280', '--virtual-time-budget=4000',
                        f'--screenshot={png}', f.as_uri()], check=True, capture_output=True)
        jpg = OUT / f'{slug}-banner.jpg'
        subprocess.run(['magick', str(png), '-strip', '-quality', '86', '-sampling-factor', '4:2:0', str(jpg)], check=True)
        print(slug, jpg.stat().st_size // 1024, 'KB')
