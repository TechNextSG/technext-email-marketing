# Email header banners for the 9 Dec all-leads set. TechNext site hero language (white UI windows, Sample data, light grid,
# brand blue), no people (owner 13 Nov). 640x280 CSS, rendered 2x -> assets/banners/dec09/NN-*.jpg.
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

# 01 coverage: three yes/no questions feed one result
def q(n, t, yes, y):
    a, b = ('p bl', 'p mu') if yes else ('p mu', 'p bl')
    return (f'<div class="w" style="left:34px;top:{y}px;width:262px;height:50px;display:flex;align-items:center;gap:10px;padding:0 12px;border-radius:12px">'
            f'<span class="h" style="width:24px;height:24px;border-radius:50%;background:#EAF0FB;color:#3167CA;display:flex;align-items:center;justify-content:center;font-size:11px">{n}</span>'
            f'<span style="font:600 11.5px Inter;flex:1">{t}</span><span class="{a}">Yes</span><span class="{b}">No</span></div>')
B['01-technext-email-eis-coverage-check'] = dict(alt='Coverage check: three yes or no questions and the 31 December 2026 e-invoicing deadline', html=
    '<svg style="position:absolute;left:57px;top:60px" width="4" height="150"><line x1="2" y1="0" x2="2" y2="150" stroke="#B9CDF0" stroke-width="2" stroke-dasharray="3 4"/></svg>'
    + q(1, 'CAS or CBA user?', True, 38) + q(2, 'Large taxpayer?', False, 116) + q(3, 'Selling online?', False, 194)
    + '<svg style="position:absolute;left:300px;top:128px" width="40" height="24">' + '<path d="M2 12h30M26 6l7 6-7 6" fill="none" stroke="#3167CA" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    + win(346, 34, 262, 214, 'Coverage check',
          '<div style="padding:14px 14px 0"><div class="k">Result</div><div class="h" style="font-size:24px;margin:4px 0 10px">Covered</div></div>'
          '<div style="display:flex;gap:12px;padding:0 14px">'
          '<div style="width:78px;border:1px solid #E7E4E9;border-radius:10px;overflow:hidden;text-align:center;flex:none">'
          '<div style="background:#D93A30;color:#fff;font:700 9px Inter;letter-spacing:1px;padding:4px 0">DEC 2026</div>'
          '<div class="h num" style="font-size:30px;line-height:40px">31</div><div style="font:500 8.5px Inter;color:#4C4C63;padding-bottom:6px">Thursday</div></div>'
          '<div style="font:500 11px/1.45 Inter;color:#4C4C63;padding-top:2px"><b style="color:#1F1F3D">E-invoicing deadline</b><br>Group: CAS or CBA user<br>'
          '<span class="p am" style="margin-top:8px">Set up before 31 Dec</span></div></div>'))

# 02 PDF vs system invoice
B['02-technext-email-pdf-is-not-an-einvoice'] = dict(alt='A PDF invoice next to a numbered, posted and locked system invoice', html=
    '<div class="w" style="left:36px;top:34px;width:206px;height:214px;filter:saturate(.2);opacity:.9">'
    '<div class="bar"><span class="p mu" style="padding:2px 6px">PDF</span><b>invoice_final.pdf</b></div>'
    '<div style="padding:14px"><div class="h" style="font-size:14px;color:#4C4C63;letter-spacing:1px">INVOICE</div>'
    '<div style="font:500 10px/1.7 Inter;color:#8888A0;margin-top:8px">No. (typed by hand)<br>Bill to: Mabuhay Foods Inc.<br>Date: 12/14/2026<br>Total: PHP 56,000.00</div></div>'
    '<div style="position:absolute;left:14px;bottom:14px"><span class="p rd">' + ico('x', '#B4321F', 11) + 'Not an e-invoice</span></div></div>'
    '<svg style="position:absolute;left:250px;top:128px" width="44" height="24"><path d="M2 12h34M30 6l7 6-7 6" fill="none" stroke="#3167CA" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    + win(300, 26, 306, 228, 'Sales invoice', rows([('Invoice no.', '<b class="num" style="color:#1F1F3D">SI-0001-000245</b>'), ('Branch', '001 Makati'),
                                                     ('Customer', 'Mabuhay Foods Inc.'), ('Total', '<span class="num">PHP 56,000.00</span>'), ('VAT 12%', '<span class="num">PHP 6,000.00</span>')])
          + '<div style="display:flex;gap:6px;padding:10px 12px"><span class="p ok">' + ico('check', '#137A4A', 11) + 'Posted</span>'
          '<span class="p bl">' + ico('lock', '#1E4691', 11) + 'Locked</span><span class="p mu">Series per branch</span></div>'))

# 03 one invoice -> four BIR reports
def rep(t, y):
    return (f'<div class="w" style="left:350px;top:{y}px;width:256px;height:46px;display:flex;align-items:center;gap:10px;padding:0 12px;border-radius:12px">'
            + ico('doc', '#3167CA', 16) + f'<span style="font:600 11.5px Inter;flex:1">{t}</span><span class="p ok">' + ico('check', '#137A4A', 10) + 'Printed</span></div>')
B['03-technext-email-cas-reports-from-one-setup'] = dict(alt='One posted invoice feeding the books of accounts, BIR Form 2307, SLSP and SAWT', html=
    win(28, 62, 214, 160, 'Invoice posted', rows([('SI-0001-000245', ''), ('Mabuhay Foods Inc.', ''), ('Total', '<span class="num">PHP 56,000.00</span>')])
        + '<div style="padding:9px 12px"><span class="p ok">' + ico('check', '#137A4A', 10) + 'Posted</span></div>')
    + '<svg style="position:absolute;left:242px;top:0" width="110" height="280" fill="none" stroke="#6FA0F5" stroke-width="1.8">'
      '<path d="M0 141C50 141 50 45 108 45"/><path d="M0 141C50 141 50 109 108 109"/><path d="M0 141C50 141 50 173 108 173"/><path d="M0 141C50 141 50 237 108 237"/>'
      '<circle cx="0" cy="141" r="4" fill="#3167CA" stroke="none"/></svg>'
    + rep('Books of accounts', 22) + rep('BIR Form 2307', 86) + rep('SLSP', 150) + rep('SAWT', 214))

# 04 current software stays, connected
B['04-technext-email-keep-your-current-software'] = dict(alt='Your current software connected to the BIR CAS set-up, nothing replaced', html=
    win(28, 52, 230, 176, 'Your software', rows([('Receipts today', '<span class="num">142</span>'), ('Cashiers online', '<span class="num">2</span>'),
                                                        ('Last sync', '<span class="num">10:42</span>')])
        + '<div style="padding:10px 12px"><span class="p mu">Stays as it is</span></div>', sample=True)
    + '<svg style="position:absolute;left:258px;top:110px" width="124" height="60" fill="none">'
      '<path d="M0 30H124" stroke="#3167CA" stroke-width="2.2" stroke-dasharray="5 5"/>'
      '<rect x="8" y="22" width="14" height="16" rx="3" fill="#3167CA"/><rect x="102" y="22" width="14" height="16" rx="3" fill="#3167CA"/>'
      '<path d="M22 26h5M22 34h5M97 26h5M97 34h5" stroke="#3167CA" stroke-width="2" stroke-linecap="round"/></svg>'
    + '<div style="position:absolute;left:280px;top:146px"><span class="p ok" style="box-shadow:0 6px 14px -6px rgba(19,122,74,.5)">' + ico('check', '#137A4A', 10) + 'Connected</span></div>'
    + win(382, 40, 228, 200, 'BIR CAS set-up', ''.join(f'<div class="r">' + ico('check', '#137A4A', 13) + f'{t}</div>' for t in
          ('Invoices in series', 'Books of accounts', '2307, SLSP, SAWT', 'Audit trail'))
          + '<div style="padding:10px 12px"><span class="p bl">As quick as 5 Days*</span></div>'))

# 05 book -> plan -> set-up
B['05-technext-email-what-happens-after-you-book'] = dict(alt='A booked 15 minute slot, a short plan and the set-up', html=
    win(26, 58, 176, 166, 'Book a time',
        '<div style="display:grid;grid-template-columns:repeat(6,1fr);gap:4px;padding:12px 12px 8px;font:600 9px Inter;color:#8888A0;text-align:center">'
        + ''.join(f'<span style="padding:6px 0;border-radius:6px;{"background:#3167CA;color:#fff" if d == "Tue" else "background:#F4F6FA"}">{d}</span>' for d in ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'))
        + '</div><div style="padding:4px 12px"><span class="p bl">' + ico('cal', '#1E4691', 11) + '10:00, 15 min</span></div>'
        '<div style="padding:8px 12px;font:500 10px Inter;color:#4C4C63">Online, with our BIR<br>Compliance Expert</div>', sample=False)
    + win(232, 44, 176, 194, 'Your plan', ''.join(f'<div class="r">' + ico('check', '#137A4A', 12) + f'{t}</div>' for t in ('What we set up', 'What we need', 'What stays with you', 'Your current system'))
          + '<div style="padding:10px 12px"><span class="p ok">Agreed with you</span></div>', sample=False)
    + win(438, 58, 176, 166, 'Set-up',
          '<div style="padding:16px 12px 0"><div class="k">Progress</div><div style="height:8px;border-radius:8px;background:#EAF0FB;margin:8px 0 6px;overflow:hidden">'
          '<div style="width:100%;height:100%;background:linear-gradient(90deg,#3167CA,#6FA0F5)"></div></div>'
          '<div class="h" style="font-size:16px;margin-top:10px">As quick as 5 Days*</div><div style="font:500 10px Inter;color:#4C4C63;margin-top:4px">Once your data is ready</div></div>', sample=False)
    + ''.join(f'<svg style="position:absolute;left:{x}px;top:128px" width="30" height="24"><path d="M2 12h20M17 7l5 5-5 5" fill="none" stroke="#3167CA" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>' for x in (203, 409)))

# 06 six records table
T = [('Bayani Trading Corp.', '008-245-117-000', 'Makati City', 'ok', 'Clean'), ('Luzon Hardware Supply', '006-781-332-000', 'Quezon City', 'ok', 'Clean'),
     ('Mabuhay Foods Inc.', '<span style="color:#B4321F">Missing TIN</span>', 'Pasig City', 'am', 'To fix'), ('Pacific Cebu Logistics', '009-114-560-002', 'Cebu City', 'ok', 'Clean'),
     ('Sampaguita Retail', '007-390-221-000', '<span style="color:#B4321F">Incomplete</span>', 'am', 'To fix'), ('Tala Office Supplies', '005-662-908-000', 'Taguig City', 'ok', 'Clean')]
B['06-technext-email-clean-six-records'] = dict(alt='A customer list with TINs and addresses, four records clean and two to fix', html=
    win(26, 20, 588, 240, 'Customers',
        '<div class="r" style="height:26px;background:#FAFBFE"><span class="k" style="width:170px">Customer</span><span class="k" style="width:130px">TIN</span><span class="k" style="width:120px">Registered address</span><span class="k" style="margin-left:auto">Status</span></div>'
        + ''.join(f'<div class="r" style="{"background:#FFF8EC" if k == "am" else ""}"><span style="width:170px;font-weight:600">{a}</span><span class="num" style="width:130px;color:#4C4C63">{b}</span>'
                  f'<span style="width:120px;color:#4C4C63">{c}</span><span class="v"><span class="p {k}">{s}</span></span></div>' for a, b, c, k, s in T)))

# 07 three providers compared
def prov(x, y, name, marks, best=False):
    items = ('Accredited, RMC 110-2026', 'Connects to your system', 'Fixes rejected invoices', 'Clear pricing in writing')
    body = ''.join(f'<div class="r" style="font-size:10.5px">' + (ico('check', '#137A4A', 12) if m else ico('x', '#C9C6D0', 12)) + f'<span style="{"" if m else "color:#8888A0"}">{t}</span></div>' for t, m in zip(items, marks))
    tag = '<div style="padding:9px 12px"><span class="p bl">Best fit</span></div>' if best else ''
    ex = 'border:2px solid #3167CA;' if best else ''
    return win(x, y, 188, 206 if best else 176, name, body + tag, sample=False, extra=ex)
B['07-technext-email-einvoicing-provider-questions'] = dict(alt='Three e-invoicing providers compared on four questions, one marked best fit', html=
    prov(24, 58, 'Provider A', (1, 1, 0, 0)) + prov(226, 36, 'Provider B', (1, 1, 1, 1), True) + prov(428, 58, 'Provider C', (1, 0, 1, 0)))

# 08 owner forwards 4 questions; chat with accountant on phone
B['08-technext-email-owner-four-questions'] = dict(alt='An email with four questions forwarded to the accountant, and their reply on a phone', html=
    win(30, 46, 318, 190, 'Fwd: 4 questions for your accountant',
        '<div class="r" style="height:26px;color:#4C4C63">' + ico('mail', '#3167CA', 12) + 'To: Accounting team</div>'
        + ''.join(f'<div class="r" style="height:28px"><span class="h" style="color:#3167CA;width:12px">{i}</span>{t}</div>' for i, t in
                  ((1, 'Are we covered by 31 December?'), (2, 'Can our system issue invoices?'), (3, 'Is our CAS or CBA current?'), (4, 'What do you need from me?'))), sample=False)
    + '<div style="position:absolute;left:400px;top:22px;width:186px;height:300px;border-radius:30px;background:#1F1F3D;padding:9px;box-shadow:0 26px 40px -20px rgba(30,70,145,.6)">'
      '<div style="width:100%;height:100%;border-radius:22px;background:#fff;overflow:hidden">'
      '<div style="height:44px;display:flex;align-items:center;gap:8px;padding:0 12px;border-bottom:1px solid #F1EFF4">'
      '<span style="width:24px;height:24px;border-radius:50%;background:#EAF0FB;display:flex;align-items:center;justify-content:center">' + ico('doc', '#3167CA', 12) + '</span>'
      '<span style="font:600 11px Inter">Accountant</span></div>'
      '<div style="padding:10px;display:flex;flex-direction:column;gap:7px;font:500 10px/1.4 Inter">'
      '<span style="align-self:flex-end;max-width:132px;background:#3167CA;color:#fff;padding:7px 9px;border-radius:12px 12px 3px 12px">Can you answer these 4 before 31 Dec?</span>'
      '<span style="align-self:flex-start;max-width:132px;background:#F1F3F8;padding:7px 9px;border-radius:12px 12px 12px 3px">Yes. Two are not sure yet.</span>'
      '<span style="align-self:flex-end;max-width:132px;background:#3167CA;color:#fff;padding:7px 9px;border-radius:12px 12px 3px 12px">Then we book 15 min with TechNext.</span>'
      '</div></div></div>')

# 09 CBA or CAS toggle
B['09-technext-email-cas-or-cba'] = dict(alt='A toggle between CBA, books only, and CAS, invoices plus books', html=
    '<div style="position:absolute;left:236px;top:20px;width:168px;height:34px;border-radius:999px;background:#fff;border:1px solid #DDE7F8;display:flex;padding:3px;box-shadow:0 10px 20px -12px rgba(30,70,145,.5)">'
    '<span class="h" style="flex:1;display:flex;align-items:center;justify-content:center;font-size:12px;color:#4C4C63">CBA</span>'
    '<span class="h" style="flex:1;display:flex;align-items:center;justify-content:center;font-size:12px;color:#fff;background:#3167CA;border-radius:999px">CAS</span></div>'
    + win(36, 74, 262, 182, 'CBA, books only', rows([('General journal', ''), ('General ledger', ''), ('Sales journal', ''), ('Purchase journal', '')])
          + '<div style="padding:9px 12px"><span class="p mu">Invoices issued elsewhere</span></div>', extra='opacity:.82')
    + win(342, 66, 266, 198, 'CAS, invoices plus books', rows([('Sales invoice', '<span class="num">SI-0001-000245</span>'), ('Books of accounts', ''), ('2307, SLSP, SAWT', ''), ('Audit trail', '')])
          + '<div style="padding:9px 12px"><span class="p bl">One system</span></div>', extra='border:2px solid #3167CA'))

# 10 how we work loop + track record
def node(x, y, icon, t):
    return (f'<div class="w" style="left:{x}px;top:{y}px;height:32px;display:flex;align-items:center;gap:6px;padding:0 11px;border-radius:999px;overflow:visible">'
            + ico(icon, '#3167CA', 13) + f'<span style="font:600 11px Inter">{t}</span></div>')
B['10-technext-email-how-we-work'] = dict(alt='Listen, Advise, Implement, Stay around the TechNext mark, with 142 projects, 90+ clients and 25+ countries', html=
    '<svg style="position:absolute;left:58px;top:38px" width="220" height="204" fill="none"><ellipse cx="110" cy="102" rx="98" ry="88" stroke="#B9CDF0" stroke-width="1.6" stroke-dasharray="4 5"/></svg>'
    '<div style="position:absolute;left:136px;top:108px;width:64px;height:64px;border-radius:50%;background:#3167CA;display:flex;align-items:center;justify-content:center;box-shadow:0 16px 30px -12px rgba(49,103,202,.7)">' + PLANE + '</div>'
    + node(130, 26, 'ear', 'Listen') + node(240, 122, 'bulb', 'Advise') + node(118, 226, 'gear', 'Implement') + node(26, 122, 'shield', 'Stay')
    + win(372, 38, 238, 204, 'Track record', ''.join(f'<div class="r" style="height:54px"><span class="h num" style="font-size:24px;color:#1E4691;width:64px">{n}</span>'
                                                       f'<span style="color:#4C4C63">{t}</span></div>' for n, t in (('142', 'projects delivered'), ('90+', 'enterprise clients'), ('25+', 'countries'))), sample=False))

# 13 January 2027 calendar + clean opening balances (1 Jan 2027 is a Friday)
cells = [''] * 5 + [str(d) for d in range(1, 32)]
cal = ''.join(f'<span style="height:20px;display:flex;align-items:center;justify-content:center;border-radius:6px;'
              + ('background:#3167CA;color:#fff;font-weight:700' if c == '1' else 'color:#4C4C63') + f'">{c}</span>' for c in cells)
B['13-technext-email-start-2027-clean-books'] = dict(alt='January 2027 calendar with the first highlighted, next to reconciled opening balances', html=
    win(32, 28, 246, 226, 'January 2027',
        '<div style="display:grid;grid-template-columns:repeat(7,1fr);gap:3px;padding:10px 12px 0;font:600 8.5px Inter;color:#8888A0;text-align:center">'
        + ''.join(f'<span>{d}</span>' for d in 'SMTWTFS') + '</div>'
        '<div class="num" style="display:grid;grid-template-columns:repeat(7,1fr);gap:3px;padding:6px 12px;font:500 10px Inter">' + cal + '</div>', sample=False)
    + win(312, 42, 298, 198, 'Opening balances, 1 Jan 2027', rows([(n, '<span class="p ok">Reconciled</span>') for n in ('Cash in bank', 'Accounts receivable', 'Accounts payable', 'Output VAT')])
          + '<div style="padding:9px 12px"><span class="p bl">Books start clean</span></div>'))


def page(inner):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="st"><div class="grid"></div><div class="glow"></div>{NET}{inner}</div></body></html>'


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
