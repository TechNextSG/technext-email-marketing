# Header banners for the WELCOME series in the short format (17 Dec 2026): W1 welcome + 15-minute plan, W2 three coverage
# questions, W3 six records + reply 1/2/3. Same visual language and helpers as ../../dec14-short/banners/build_banners_dec14.py
# (white UI windows, Sample data, light grid, brand blue, Nexi with one reaction). 640x280 CSS, 2x -> assets/banners/dec17/.
# Usage: python build_banners_dec17.py [01 02 03]
import pathlib, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'dec14-short' / 'banners'))
import build_banners_dec14 as P  # noqa: E402  (OK/BL/MU, badge, tall, POSE, and BB helpers)

BB = P.BB
ROOT = HERE.parents[2]
OUT = ROOT / 'assets/banners/dec17'
SRC = HERE / 'html'
win, rows, tilt, arrow, mark, nx = BB.win, BB.rows, BB.tilt, BB.arrow, BB.mark, BB.nx
OK, BL, MU, badge, tall = P.OK, P.BL, P.MU, P.badge, P.tall

B = {}

# W1 welcome: the 15-minute call, then the three things to have ready
B['01-technext-email-welcome-15-minute-plan'] = dict(
    alt='A 15-minute online call with an expert adviser, then a short list of what to have ready: one recent invoice, your branches and invoice series, and the software you use, with Nexi waving hello',
    html=win(100, 66, 180, 150, 'Call',
             '<div style="padding:12px 14px 4px"><div class="k">Expert adviser</div><div class="h" style="font-size:30px;margin:4px 0 2px;color:#3167CA">15 min</div>'
             '<div style="font:500 11px Inter;color:#55556E">Online, no charge</div></div>'
             f'<div style="padding:8px 14px">{OK("Your software stays")}</div>', sample=False, extra='z-index:2;')
    + arrow(286, 140, 30)
    + win(322, 56, 250, 168, 'Before the call', tall([
        (badge(1), 'One recent invoice', 'Any one will do', OK('Ready')),
        (badge(2), 'Branches and series', 'Who issues invoices', OK('Ready')),
        (badge(3), 'Software you use', 'POS, accounting, payroll', OK('Ready'))]), extra=tilt(-10, 0, 'left center') + 'z-index:3;'))

# W2 coverage: three questions, each with its answer still to confirm, and the next step
B['02-technext-email-welcome-three-questions'] = dict(
    alt='Coverage check with three questions: do you use a CAS or CBA, are you a large taxpayer, do you sell online, each marked to check with your accountant, then the next step, with Nexi thinking',
    html=win(20, 56, 330, 168, 'Coverage check', tall([
        (badge(1), 'CAS or CBA registered?', 'Computerised books', MU('Check')),
        (badge(2), 'Large taxpayer?', 'Large Taxpayers Service', MU('Check')),
        (badge(3), 'Selling online?', 'E-commerce sellers', MU('Check'))]), extra='z-index:2;')
    + arrow(356, 140, 30)
    + win(392, 76, 170, 128, 'Next step',
          '<div style="padding:12px 14px 4px"><div class="k">Any yes</div><div class="h" style="font-size:18px;margin:3px 0 6px">How, not if</div></div>'
          f'<div style="padding:4px 14px">{BL("Your RDO confirms")}</div>', sample=False, extra=tilt(-14, 2, 'left center') + 'z-index:3;'))

# W3 six records + reply: the clean-up list ticked, then a reply with 1, 2 or 3
B['03-technext-email-welcome-six-records'] = dict(
    alt='Data clean-up list of six records, from customer TINs to products and VAT, all ticked clean, then a reply card with options 1, 2 and 3, with Nexi presenting',
    html=win(20, 30, 300, 222, 'Data clean-up', rows([
        ('Customer TINs and names', OK('Clean')), ('Customer addresses', OK('Clean')), ('Invoice series per branch', OK('Clean')),
        ('Chart of accounts', OK('Clean')), ('Opening balances', OK('Clean')), ('Products and VAT', OK('Clean'))]), extra='z-index:2;')
    + arrow(326, 140, 30)
    + win(362, 70, 190, 140, 'Reply',
          '<div style="padding:12px 14px 6px"><div class="k">One number</div></div>'
          f'<div style="display:flex;gap:10px;padding:4px 14px 10px">{badge(1, 30)}{badge(2, 30)}{badge(3, 30)}</div>'
          f'<div style="padding:2px 14px">{BL("1 = talk this week")}</div>', sample=False, extra=tilt(-12, 2, 'left center') + 'z-index:3;'))

NXP = {
    '01': ('hello', 'R', (100, 582), [('star', 30, -36, 16), ('star', 8, -18, 10)]),
    '02': ('think', 'R', (20, 572), [('dots', 20, -44, 28)]),
    '03': ('present', 'R', (20, 562), [('star', 28, -38, 18), ('star', 6, -22, 11)]),
}
for _slug, _d in B.items():
    pose, side, (x0, x1), marks = NXP[_slug[:2]]
    z0, z1 = BB.ZONE[side]
    sc = min(1.0, (z1 - z0) / (x1 - x0))
    tx = (z0 - x0 * sc) if side == 'L' else (z1 - x1 * sc)
    stage = (f'<div style="position:absolute;left:0;top:0;width:640px;height:280px;z-index:2;transform:translateX({tx:.1f}px) scale({sc:.3f});'
             f'transform-origin:0 50%">{_d["html"]}</div>')
    ratio, cxf = P.POSE[pose]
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
