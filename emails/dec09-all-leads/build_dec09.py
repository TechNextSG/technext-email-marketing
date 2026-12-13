# TechNext email marketing to ALL CRM leads (spam excluded), 9 Dec 2026 - technext.odoo.com, Odoo Email Marketing on crm.lead.
# Audience (read-only count 9 Dec): 297 unique emails after removing tag "Web form: Other form", "Possible spam", "Check: likely junk",
# lost reason Fake / spam, the 2 Nov Let's Talk spam burst, the Oct F&B research list, internal/test addresses and leads with no email.
# 13 templates, each with its own value hook. Same shell, tokens and copy rules as dec03-crm (imports build_dec03 + nov21 kit).
# Usage: python build_dec09.py -> emails/dec09-all-leads/NN-technext-email-*.html (Odoo-ready), preview/, text/dec09-all-leads/, index.html
import html, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'dec03-crm'))
sys.path.insert(0, str(HERE.parent / 'nov21'))
import build_dec03 as D  # noqa: E402
sys.path.insert(0, str(HERE / 'banners'))
import build_banners as BN  # noqa: E402
K = D.K

ROOT = HERE.parent.parent
OUT_P, OUT_T = HERE / 'preview', ROOT / 'text/dec09-all-leads'
INK, BLUE, BLUE7, BLUE05, BODY, MUTED, LINE, ALT = D.INK, D.BLUE, D.BLUE7, D.BLUE05, D.BODY, D.MUTED, D.LINE, D.ALT
FH, FB, OFFER, CTA, BOOK, LAW = D.FH, D.FB, D.OFFER, D.CTA, D.BOOK, D.DEADLINE_LAW
# Owner 9 Dec: every CTA button goes DIRECTLY to the Odoo appointment page (no /book/ short-link redirect).
# /appointment/2 = 'Secure Your BIR Compliance Blueprint (15-Min Call)', public (200 without token).
BOOK = 'https://technext.odoo.com/appointment/2'
p, h2, hl, button, steps, split, hi, note, sign = D.p, D.h2, D.hl, D.button, D.steps, D.split, D.hi, D.note, D.sign

# Wider audience than the 3 Dec set (some came through other forms), so the footer reason is wider too.
K.DISCLAIMER = K.DISCLAIMER.replace('TechNext is an Odoo Ready Partner.', 'TechNext is an Odoo Ready Partner (Singapore).', 1)  # owner rule 28 Oct
assert '(Singapore)' in K.DISCLAIMER
D.WHY_YOU = ('You are receiving this because you contacted TechNext through our website, booking page, ads or email. '
             'Not relevant any more? Unsubscribe below and we will stop.')

GAP = '<div style="height:26px;line-height:26px;font-size:0;">&nbsp;</div>'
SP10 = '<div style="height:10px;line-height:10px;font-size:0;">&nbsp;</div>'
SP14 = '<div style="height:14px;line-height:14px;font-size:0;">&nbsp;</div>'  # breathing room under a button in the letters
DEC31 = f'<b style="color:{INK};">31 December 2026</b>'

# ---------------------------------------------------------------- 14 Dec unify pass
# Owner 14 Dec: "some text are not properly format/unify". One type scale for every email:
#   subtitle 16 grey/24 | greeting 16 ink/26 | hook 18 ink/27 | body 16 grey/26 | list + box text 14 grey/22
#   notes 13 muted/20 | box kicker 12 caps blue/1.2px | section heading 16/800 ink | numbers = round badges | ticks blue
# Also: no Jeric anywhere (owner 14 Dec "remove jeric, just mention TechNext team"); no U+2011 hyphens in the output
# (normal hyphen + nowrap span); comparison tables stack on phones; editor shows "Hi there," for the name field.


def p(t, mb=14, size=16, lh=26, color=BODY):
    """Body paragraph. Default = the one body style, 16px grey on 26px."""
    return K.p(t, mb, size, lh, color)


def muted(t):
    """Small muted note inside the body (same as the note under the button)."""
    return K.p(t, 0, 13, 20, MUTED)


D.FIRST = '<t t-out="(object.contact_name or \'\').split(\' \')[0] or \'there\'">there</t>'  # editor shows "there"
D.SAMPLE = {D.FIRST: 'Maria'}
# Gmail turned part of the address into a map link ("261 Waterloo Street, #03" linked, "-36" not): zero-width breaks stop it.
K.LEGAL = ('TECHNEXT PTE. LTD. (UEN 202699888G) &middot; 261&#8203; Waterloo&#8203; Street, #03&#8203;-36, '
           'Waterloo&#8203; Centre, Singapore&#8203; 180261')

TALK_TXT = ('In 15 minutes you will know if you are covered, what your set&#8209;up needs and how soon it can start. '
            'Online, at no charge, and your current system stays.')
TALK = note(TALK_TXT)


def badge(n, fill=BLUE05):
    return (f'<div style="width:30px;height:30px;line-height:30px;border-radius:30px;background-color:{fill};text-align:center;'
            f'{FH}font-size:13px;font-weight:800;color:{BLUE};">{n}</div>')


def section(t):
    """Section heading in the body (same everywhere)."""
    return f'<div style="{FH}font-size:16px;line-height:22px;font-weight:800;color:{INK};padding-bottom:12px;">{t}</div>'


def kicker(t, color=BLUE7):
    return f'<div style="{FB}font-size:12px;line-height:16px;font-weight:600;letter-spacing:1.2px;text-transform:uppercase;color:{color};padding-bottom:6px;">{t}</div>'


def checks(items, title=None):
    """Tick list in a blue box (blue ticks, blue kicker, 14px grey text like every other list)."""
    rows = ''.join(f'<tr><td width="26" valign="top" style="padding:0 0 11px 0;{FB}font-size:14px;line-height:22px;font-weight:700;color:{BLUE};">&#10003;</td>'
                   f'<td valign="top" style="padding:0 0 11px 0;{FB}font-size:14px;line-height:22px;color:{BODY};">{it}</td></tr>' for it in items)
    return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-radius:14px;border-collapse:separate;background-color:{BLUE05};" bgcolor="{BLUE05}">'
            f'<tr><td style="padding:20px 22px 10px 22px;">' + (kicker(title) if title else '')
            + f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{rows}</table></td></tr></table>')


def window(title, rows):
    """Odoo-style UI card. Dots are text glyphs (Odoo drops empty inline-block spans) and the title never wraps."""
    dots = ''.join(f'<span style="color:{c};">&#9679;</span>' for c in ('#FF5F57', '#FEBC2E', '#28C840'))
    out = [f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border:1px solid {LINE};border-radius:14px;border-collapse:separate;background-color:#FFFFFF;">',
           f'<tr><td bgcolor="{ALT}" style="background-color:{ALT};border-bottom:1px solid {LINE};border-radius:14px 14px 0 0;padding:11px 16px;">'
           f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
           f'<td style="white-space:nowrap;{FB}font-size:10px;line-height:16px;letter-spacing:2px;">{dots}'
           f'<span style="padding-left:6px;{FB}font-size:12px;line-height:16px;letter-spacing:0;font-weight:600;color:{INK};">{title}</span></td>'
           f'<td align="right" style="white-space:nowrap;{FB}font-size:10px;line-height:14px;font-weight:600;letter-spacing:.8px;text-transform:uppercase;color:{MUTED};">Sample data</td></tr></table></td></tr>',
           '<tr><td style="padding:4px 16px 6px 16px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">']
    for i, (label, val, kind) in enumerate(rows):
        bb = '' if i == len(rows) - 1 else f'border-bottom:1px solid {LINE};'
        out.append(f'<tr><td style="padding:11px 0;{bb}{FB}font-size:14px;line-height:20px;font-weight:600;color:{INK};">{label}</td>'
                   f'<td align="right" style="padding:11px 0;{bb}">{K.pill(val, kind)}</td></tr>')
    out.append('</table></td></tr></table>')
    return ''.join(out)


def compare(head, rows):
    """Comparison table. Desktop: label column + 2 columns. Phone (<=620px): the label moves to its own row above
    the two columns, so the text gets the full width instead of three thin columns."""
    cell = f'{FB}font-size:14px;line-height:22px;color:{BODY};'
    lab_st = f'{FB}font-size:13px;line-height:20px;font-weight:600;color:{INK};'
    out = [f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border:1px solid {LINE};border-radius:14px;border-collapse:separate;">',
           f'<tr><td class="cmp-lab" width="26%" style="padding:12px 12px;border-bottom:1px solid {LINE};"></td>'
           + ''.join(f'<td class="cmp-v{i + 1}" width="37%" valign="top" bgcolor="{BLUE05}" style="background-color:{BLUE05};padding:12px 12px;border-bottom:1px solid {LINE};border-left:1px solid {LINE};{FH}font-size:14px;line-height:20px;font-weight:800;color:{BLUE7};">{h}</td>'
                     for i, h in enumerate(head)) + '</tr>']
    for i, r in enumerate(rows):
        bb = '' if i == len(rows) - 1 else f'border-bottom:1px solid {LINE};'
        out.append(f'<tr class="cmp-m" style="display:none;mso-hide:all;"><td colspan="3" style="padding:12px 12px 0 12px;{lab_st}">{r[0]}</td></tr>')
        out.append(f'<tr><td class="cmp-lab" valign="top" style="padding:12px 12px;{bb}{lab_st}">{r[0]}</td>'
                   + ''.join(f'<td class="cmp-v{j + 1} cmp-c" valign="top" style="padding:12px 12px;{bb}border-left:1px solid {LINE};{cell}">{c}</td>' for j, c in enumerate(r[1:])) + '</tr>')
    out.append('</table>')
    return ''.join(out)


CMP_CSS = (' .cmp-lab{display:none !important;}\n .cmp-m{display:table-row !important;}\n'
           ' .cmp-v1,.cmp-v2{width:50% !important;}\n .cmp-v1{border-left:0 !important;}\n .cmp-c{padding-top:6px !important;}\n')


def split(we, you):
    """Our part / your part columns (kickers 12px like every other kicker)."""
    return (K.split(we, you).replace('font-size:11px;line-height:15px;font-weight:600;letter-spacing:1.2px;',
                                     'font-size:12px;line-height:16px;font-weight:600;letter-spacing:1.2px;')
            .replace('font-size:13px;line-height:20px;color:', 'font-size:14px;line-height:22px;color:')
            .replace('font-size:14px;line-height:21px;', 'font-size:14px;line-height:22px;')
            .replace('font-size:17px;line-height:23px;', 'font-size:17px;line-height:24px;'))


NB_RUN = re.compile(r'[A-Za-z0-9]+(?:‑[A-Za-z0-9]+)+')


def unify_hyphens(h):
    """U+2011 (no-break hyphen) is missing from some mail fonts and shows in a fallback face. Use a normal hyphen
    and keep the word together with a nowrap span instead. Only text between tags is touched."""
    h = h.replace('&#8209;', '‑')
    parts = re.split(r'(<style.*?</style>|<[^>]+>)', h, flags=re.S)
    for i in range(0, len(parts), 2):
        if '‑' in parts[i]:
            parts[i] = NB_RUN.sub(lambda m: '<span style="white-space:nowrap;">' + m.group(0).replace('‑', '-') + '</span>', parts[i])
    return ''.join(parts).replace('‑', '-')

# Segments (unique emails, 9 Dec)
SEG_A = 'A &middot; Open leads (28)'
SEG_C = 'C &middot; Lost, could come back (19)'
SEG_D = 'D &middot; Not a prospect, 17 businesses'
SEG_ALL = 'A + C + D (274)'


def offer_line(lead='That is where our'):
    return p(f'{lead} <b style="color:{INK};">{OFFER}</b> comes in. We set up one system that issues your invoices and keeps your books, '
             f'connect it to the POS or accounting software you already use, and have it running as quick as 5 Days* once your data is ready.', 22)


def hook(t):
    """Strong opening line under the greeting: bigger, ink colour."""
    return p(t, 16, 18, 27, INK)


def stats():
    cells = ''.join(f'<td class="stack" width="33%" valign="top" style="padding:0 10px 12px 0;"><div style="{FH}font-size:28px;line-height:32px;font-weight:800;color:{BLUE7};">{n}</div>'
                    f'<div style="{FB}font-size:13px;line-height:19px;color:{BODY};">{t}</div></td>' for n, t in K.PROOF)
    return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-top:1px solid {LINE};border-bottom:1px solid {LINE};">'
            f'<tr><td style="padding:18px 0 6px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>{cells}</tr></table></td></tr></table>')


def numbered(items):
    """Reply options in the letters: round number badges, like every other numbered list."""
    rows = ''.join(f'<tr><td width="44" valign="top" style="padding:0 0 14px 0;">{badge(n)}</td>'
                   f'<td valign="top" style="padding:2px 0 14px 0;{FB}font-size:16px;line-height:26px;color:{INK};">{t}</td></tr>' for n, t in items)
    return f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{rows}</table>'


def value(title, rows, kicker_t='Worth knowing'):
    """Owner 9 Dec: every email gives the reader something of real use for their business, not only a pitch.
    Rows keyed '1.', '2.' ... render as a numbered list with round badges (white, on the blue box)."""
    if all(re.fullmatch(r'\d+\.?', b) for b, _ in rows):
        items = ''.join(f'<tr><td width="40" valign="top" style="padding:0 0 10px 0;">{badge(b.rstrip("."), "#FFFFFF")}</td>'
                        f'<td valign="top" style="padding:4px 0 10px 0;{FB}font-size:14px;line-height:22px;color:{BODY};">{t}</td></tr>' for b, t in rows)
    else:
        items = ''.join(f'<tr><td style="padding:0 0 12px 0;{FB}font-size:14px;line-height:22px;color:{BODY};">'
                        f'<b style="color:{INK};">{b}</b> {t}</td></tr>' for b, t in rows)
    return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-collapse:separate;border-radius:14px;background-color:{BLUE05};border-left:4px solid {BLUE};" bgcolor="{BLUE05}">'
            f'<tr><td style="padding:20px 22px 8px 20px;">' + kicker(kicker_t)
            + f'<div style="{FH}font-size:17px;line-height:24px;font-weight:800;color:{INK};padding-bottom:12px;">{title}</div>'
            f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{items}</table></td></tr></table>')


# Owner 9 Dec: "give them reason why they need to buy our service". Three reasons per email, varied, no Excel-to-system pitch.
WHY = {
    'reg': ('Registered right the first time.', 'We match your CAS or CBA registration to the system you actually run, branches included, so there is no second trip to your RDO.'),
    'fields': ('Invoices checked before they go out.', 'We set the system so a VAT customer&rsquo;s invoice needs their name and TIN, takes the next number in the branch series and shows the VAT on its own line.'),
    'reports': ('Month&#8209;end without the rebuild.', 'Books, 2307, SLSP and SAWT print from the same records your team already keeps.'),
    'keep': ('Your software stays.', 'We connect to the POS or accounting software you use today. Nobody retrains in December.'),
    'people': ('One team that answers.', 'Our own BIR Compliance Experts in Taguig City set it up with you and stay for the month&#8209;end questions.'),
    'records': ('Five years of records, in one place.', 'Every invoice, entry and change sits in one system with an audit trail, ready when your accountant or auditor asks.'),
}


def why_us(*keys):
    rows = ''.join(f'<tr><td width="26" valign="top" style="padding:0 0 11px 0;{FB}font-size:14px;line-height:22px;font-weight:700;color:{BLUE};">&#10003;</td>'
                   f'<td valign="top" style="padding:0 0 11px 0;{FB}font-size:14px;line-height:22px;color:{BODY};"><b style="color:{INK};">{WHY[k][0]}</b> {WHY[k][1]}</td></tr>' for k in keys)
    return (GAP + section('Why businesses hand this to us') +
            f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{rows}</table>'
            '<div style="height:10px;line-height:10px;font-size:0;">&nbsp;</div>')


E = {}

# ---------------------------------------------------------------- 01 coverage
E['01-technext-email-eis-coverage-check'] = dict(
    seg='A + C (47), then D (17)', send='SCHEDULED Thu 10 Dec, 06:00 (A, C, 47) &middot; Fri 11 Dec, 06:00 (D, 17)', layout='card', strip=False,
    angle='Clarity: am I covered?', video='60 sec "Am I covered?" explainer (3 questions on screen)',
    subject='Check if BIR e-invoicing covers your business',
    pre='Three yes&#8209;or&#8209;no questions, five minutes with your accountant, and you know where you stand. Then see how our 5 Days* BIR CAS Set&#8209;Up fits.',
    eyebrow='BIR e&#8209;invoicing check',
    h1=f'Is your business covered by {hl("BIR&nbsp;e&#8209;invoicing")}?',
    sub='Three questions settle it, before the 31 December BIR EIS (E&#8209;Invoicing) Deadline.',
    body=lambda: hi()
    + hook('Most businesses we speak to still cannot answer one simple question: does the BIR e&#8209;invoicing rule cover us? Every week without that answer is a week less to prepare.')
    + p(f'The deadline is {DEC31}, under {LAW}. Three questions settle it:', 22, 16, 26)
    + steps([('Do you use a CAS or a CBA?', 'Businesses with a registered computerised accounting system (CAS) or computerised books of accounts (CBA) are covered.'),
             ('Are you a large taxpayer?', 'Taxpayers under the Large Taxpayers Service are covered.'),
             ('Do you sell online?', 'E&#8209;commerce sellers are covered. Micro taxpayers are exempt.')])
    + GAP + p('A yes to any of them means the question is no longer if, but how. And the how takes preparation: clean data, the right registration, and invoices that come out of your system numbered and locked. Your accountant or RDO confirms coverage; we never decide that for you.', 10)
    + GAP + value('Covered or not, this already applies to you', [
        ('The invoice proves the sale.', 'Since the Ease of Paying Taxes (EOPT) Act, the invoice is the document for goods and services alike. The official receipt no longer does that job.'),
        ('Your customers need your invoice to claim VAT.', 'A VAT&#8209;registered customer claims input VAT from your invoice, so it has to show their name and TIN. When it does not, the correction lands back on your desk.'),
        ('Your books are kept for five years.', 'Records spread across files and laptops are the ones that go missing when someone asks for them.')], kicker_t='Under the EOPT Act')
    + why_us('reg', 'fields', 'keep') + offer_line() + button(CTA, BOOK) + TALK
    + sign(D.SIGN_TEAM),
)

# ---------------------------------------------------------------- 02 myths
E['02-technext-email-pdf-is-not-an-einvoice'] = dict(
    seg=SEG_C, send='Mon 14 Dec, 06:00 (C)', layout='card', strip=False,
    angle='Myth-busting: four costly assumptions', video='30 sec reel "A PDF is not an e-invoice" (myth vs fact cards)',
    subject='Your PDF invoice is not a BIR e-invoice',
    pre='&ldquo;We already send PDFs&rdquo; is the assumption we correct most often. Four myths, four facts. 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='Four myths, four facts',
    h1=f'Your PDF invoice is {hl("not a BIR e&#8209;invoice")}',
    sub='What your system has to do before the 31 December BIR EIS (E&#8209;Invoicing) Deadline.',
    body=lambda: hi()
    + hook('&ldquo;We already send PDF invoices, so we are fine.&rdquo; We hear it every week. It is the assumption we correct most often, and the one teams usually discover too late.')
    + p('Here are the four assumptions we hear most, next to what the rules actually say:', 20, 16, 26)
    + compare(['What people assume', 'What the rules say'], [
        ('Myth 1', 'A PDF made in Word or Excel counts.', 'An e&#8209;invoice is generated by the system, numbered in its branch series and locked once posted.'),
        ('Myth 2', 'Our software already sends invoices to the BIR.', 'Issuing e&#8209;invoices from your own system comes first. Sending the data to the BIR&rsquo;s EIS is a separate step, with its own rules still to come.'),
        ('Myth 3', 'Small businesses are all exempt.', 'Micro taxpayers are exempt. CAS and CBA users, large taxpayers and e&#8209;commerce sellers are covered.'),
        ('Myth 4', 'It can wait until January.', f'Covered businesses issue e&#8209;invoices by the deadline above ({LAW}).')])
    + GAP + value('Pull your last invoice and check five things', [
        ('1.', 'The word &ldquo;Invoice&rdquo; at the top, not &ldquo;Official Receipt&rdquo;.'),
        ('2.', 'Your registered name, address and TIN.'),
        ('3.', 'A serial number from the registered series for that branch.'),
        ('4.', 'For a VAT&#8209;registered customer, their name and TIN.'),
        ('5.', 'The VAT shown as its own amount.')], kicker_t='A two&#8209;minute check')
    + SP10 + p('Missed one? That is the invoice your customer&rsquo;s accountant sends back.', 0, 13, 20, MUTED)
    + why_us('fields', 'reg', 'people')
    + offer_line('If myth 1 sounded familiar, that is where our')
    + button(CTA, BOOK) + TALK + sign(D.SIGN_TEAM),
)

# ---------------------------------------------------------------- 03 outputs
E['03-technext-email-cas-reports-from-one-setup'] = dict(
    seg=SEG_A, send='Mon 14 Dec, 06:00 (A)', layout='card', strip=False,
    sub='Books, 2307, SLSP and SAWT from the same records, before the 31 December BIR EIS (E&#8209;Invoicing) Deadline.',
    angle='Show the result: the reports they get', video='60 to 90 sec screen walk: invoice posted, then books, 2307, SLSP, SAWT printed (sample data)',
    subject='Every BIR report from one BIR CAS set-up',
    pre='Books, 2307, SLSP and SAWT printed from the records you already keep. No more month&#8209;end rebuilds. 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='What your finance team gets',
    h1=f'{hl("One BIR CAS set&#8209;up")}, every report your accountant asks for',
    body=lambda: hi()
    + hook('If month&#8209;end still means someone rebuilding 2307s, SLSP and SAWT in spreadsheets, your team is doing work a proper CAS does for you. With one, the reports print from the records you already keep.')
    + p('Part of your BIR CAS set&#8209;up: books, 2307, SLSP, SAWT. This is what your finance team works from:', 20, 16, 26)
    + window('BIR reports', [('Books of accounts', 'From the system', 'ok'), ('BIR Form 2307', 'From the system', 'ok'),
                               ('SLSP, sales and purchases', 'From the system', 'ok'), ('SAWT', 'From the system', 'ok'),
                               ('Audit trail', 'Who, what, when', 'blue')])
    + GAP + p('Same records, same numbers, every report. No copying between files, fewer questions from your auditor, and a month&#8209;end that no longer depends on one person&rsquo;s spreadsheet.', 18)
    + value('What does month&#8209;end cost you today?', [
        ('Count the hours.', 'Days one person spends each month rebuilding 2307, SLSP and SAWT, times 12. That is the time a year your team spends copying numbers that already exist.'),
        ('Count the corrections.', 'Every 2307 a supplier sends back, and every report that does not match your books, is the same work done twice.'),
        ('Count the risk.', 'When one person holds the spreadsheet, month&#8209;end stops when they are on leave.')], kicker_t='Do the maths')
    + why_us('reports', 'records', 'keep')
    + offer_line() + button(CTA, BOOK) + TALK + sign(D.SIGN_TEAM),
)

# ---------------------------------------------------------------- 04 keep software
E['04-technext-email-keep-your-current-software'] = dict(
    seg='A + C', send='Tue 19 Jan, 06:00 (A, C)', layout='card', strip=False,
    angle='Remove the fear: no system swap', video=None,
    subject='Set up BIR CAS and keep your current software',
    pre='No system swap and no December retraining. Our 5 Days* BIR CAS Set&#8209;Up connects to the POS or accounting software your team already uses.',
    eyebrow='No system swap',
    h1=f'Set up {hl("BIR CAS")} and keep your current&nbsp;software',
    body=lambda: hi()
    + hook('The worry we hear most from finance teams: &ldquo;We cannot retrain everyone right now.&rdquo; You do not have to. Your team keeps the software it knows, and we connect the BIR side to it.')
    + p('Here is the difference between swapping your whole system and what we actually do:', 20, 16, 26)
    + compare(['Swapping your whole system', f'Our {OFFER}'], [
        ('Your POS and accounting software', 'Replaced', 'Stays. We connect to it.'),
        ('Your team', 'Learns a new system', 'Keeps working the way it does today'),
        ('Time to start', 'A long project plan', 'As quick as 5 Days*, once your data is ready'),
        ('Who sets the scope', 'The vendor', 'You, after 15 minutes with our BIR Compliance Expert')])
    + GAP + value('Why connecting beats replacing', [
        ('Your sales history stays where it is.', 'No migration of years of transactions, no gap in your records.'),
        ('Only the BIR part changes.', 'Invoices are numbered and locked, and the reports print from the same records.'),
        ('Your staff keep their speed.', 'The people who know your system best keep using it, in your busiest month.')])
    + why_us('reg', 'fields', 'people')
    + p('We recommend what fits and say why. If you need less than you expected, we will tell you.', 22)
    + button(CTA, BOOK) + TALK + sign(D.SIGN_TEAM),
)

# ---------------------------------------------------------------- 05 how it works
E['05-technext-email-what-happens-after-you-book'] = dict(
    seg=SEG_A, send='Wed 16 Dec, 06:00 (A)', layout='card', strip=False,
    sub='One short talk, then your set&#8209;up, before the 31 December BIR EIS (E&#8209;Invoicing) Deadline.',
    angle='Lower the barrier: the next step is small', video='45 sec "How it works" with Nexi (book, plan, set-up; no day-by-day)',
    subject='Book 15 minutes, leave with your BIR CAS plan',
    pre='15 minutes, no slides, and you leave knowing what to set up and when. Then your 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='How it works',
    h1=f'Book 15 minutes, leave with your {hl("BIR&nbsp;CAS plan")}',
    body=lambda: hi()
    + hook('Booking a call with a vendor usually means an hour of slides and a sales pitch. Ours is 15 minutes with a BIR Compliance Expert, and you leave with a plan.')
    + steps([('A 15&#8209;minute talk', 'Online, with our BIR Compliance Expert. We ask how you invoice and keep your books today.'),
             ('Your plan, in plain terms', 'What the set&#8209;up covers, what we need from you, and what stays with your accountant.'),
             ('Your set&#8209;up, as quick as 5 Days*', 'We set up the system with you and connect it to the software you already use.')])
    + '<div style="height:28px;line-height:28px;font-size:0;">&nbsp;</div>'
    + value('Bring three things and the 15 minutes go twice as far', [
        ('One recent invoice.', 'Any one. It shows us how your invoices are issued today.'),
        ('Your branches and their invoice series.', 'Each branch issues its own series, so this sets the size of the job.'),
        ('The names of the software you use.', 'POS, accounting, payroll. We tell you on the call what connects.')], kicker_t='Before the call')
    + GAP + section('Clear on who does what') + split(D.WE_A2, D.YOU)
    + GAP + button(CTA, BOOK) + note(TALK_TXT + ' Prefer a phone call? Reply with your mobile number and a good time.')
    + sign(D.SIGN_TEAM),
)

# ---------------------------------------------------------------- 06 data clean-up
E['06-technext-email-clean-six-records'] = dict(
    seg=SEG_C, send='Wed 16 Dec, 06:00 (C)', layout='card', strip=False,
    angle='Useful work they can do today, with or without us', video=None,
    subject='Six records to clean before your BIR CAS set-up',
    pre='The fastest set&#8209;ups start with clean data. Six records your finance team can sort this week, with or without us. 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='For your finance team',
    h1=f'Six records to clean before your {hl("BIR&nbsp;CAS set&#8209;up")}',
    sub='Sort them this week, ahead of the 31 December BIR EIS (E&#8209;Invoicing) Deadline.',
    body=lambda: hi()
    + hook('The set&#8209;ups that run fastest all have one thing in common: the data was clean before anyone touched the system.')
    + p('You can sort these six this week, whether you work with us or not:', 20, 16, 26)
    + steps([('Customer TINs and registered names', 'Each customer matched to the name and TIN on their BIR registration.'),
             ('Customer addresses', 'Complete registered business addresses for every customer you invoice.'),
             ('Invoice series per branch', 'One series per branch, no gaps, no manual numbering.'),
             ('Chart of accounts', 'Only the accounts you actually use, with VAT accounts clearly set.'),
             ('Opening balances', 'Reconciled to your last closed month.'),
             ('Products and services', 'Each item with the right VAT treatment: 12%, zero&#8209;rated or exempt.')])
    + GAP + value('Why record 1 matters most', [
        ('A wrong TIN is your customer&rsquo;s problem first.', 'Their accountant needs your invoice to show their name and TIN to claim input VAT. A wrong one means a corrected invoice, and a customer who remembers it.'),
        ('It is the cheapest fix you will make all year.', 'One morning matching TINs now saves chasing them invoice by invoice later.')])
    + GAP + p(f'Every record sorted now is time saved later. Clean data is what makes &ldquo;as quick as 5 Days*&rdquo; possible, and it is the first thing we check together in our <b style="color:{INK};">{OFFER}</b>.', 0)
    + why_us('fields', 'reg', 'reports')
    + button(CTA, BOOK) + TALK + sign(D.SIGN_TEAM),
)

# ---------------------------------------------------------------- 07 provider questions
E['07-technext-email-einvoicing-provider-questions'] = dict(
    seg=SEG_A, send='Fri 18 Dec, 06:00 (A)', layout='card', strip=False,
    angle='Buyer guide: protect them from a bad provider', video=None,
    subject='Six questions before you pick an e-invoicing provider',
    pre='Any e&#8209;invoicing provider you use must hold BIR accreditation. Six questions to ask every one of them. 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='Before you sign',
    h1=f'Six questions before you pick an {hl("e&#8209;invoicing provider")}',
    sub='Ask them before the 31 December BIR EIS (E&#8209;Invoicing) Deadline.',
    body=lambda: hi()
    + hook('Under RMC 110&#8209;2026, an e&#8209;invoicing service provider must hold BIR accreditation before it sells its solution. Choose badly and you will feel it every month: slow support at year&#8209;end, and invoice errors nobody owns.')
    + p('Before you sign with one, ask:', 20, 16, 26)
    + steps([('Is your solution accredited under RMC 110&#8209;2026?', 'Accreditation covers a specific solution, not the company. Ask for the certificate.'),
             ('Which systems do you connect to?', 'If yours is not on the list, the connection is a separate project.'),
             ('Who fixes an invoice error?', 'Find out who reads the error and who corrects the record.'),
             ('How are you priced?', 'Per invoice, per month or per branch. Get it in writing.'),
             ('Where is our data stored, and for how long?', 'Your invoices are tax records. Know where they live.'),
             ('Who answers in the last week of December?', 'Year&#8209;end is when every finance team needs help at once.')])
    + GAP + p(f'One thing comes before any provider: your system has to generate, number and lock each invoice. That is what our <b style="color:{INK};">{OFFER}</b> covers, as quick as 5 Days*.', 14)
    + p('Sending invoice data to the BIR&rsquo;s EIS is a separate step, with rules still to come. The system has no built&#8209;in EIS connection, and TechNext does not provide one. When you need one, we assess the provider options with you and quote any connection separately.', 0, 13, 20, MUTED)
    + why_us('people', 'reg', 'keep')
    + button(CTA, BOOK) + TALK + sign(D.SIGN_TEAM),
)

# ---------------------------------------------------------------- 08 owner brief
E['08-technext-email-owner-four-questions'] = dict(
    seg=SEG_D, send='Tue 15 Dec, 06:00 (D, 17)', layout='card', strip=False,
    angle='Business owner brief: forwardable to the accountant', video=None,
    subject='Four e-invoicing questions for your accountant',
    pre='Four questions, one page, two minutes. Forward it to your accountant and you will both know where you stand. 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='For business owners',
    h1=f'Four {hl("e&#8209;invoicing")} questions for your&nbsp;accountant',
    sub='Get the answers this week, before the 31 December BIR EIS (E&#8209;Invoicing) Deadline.',
    body=lambda: hi()
    + hook('You do not need to learn the BIR rules. You need four clear answers from the person who keeps your books.')
    + steps([('Are we covered by the e&#8209;invoicing rule?', 'If yes, as which group: CAS or CBA user, large taxpayer or online seller.'),
             ('Can our system issue invoices on its own?', 'Numbered in series per branch and locked once posted. A PDF from a word processor does not count.'),
             ('Is our CAS or CBA registration current?', 'Does it match the system we actually use today, branches included?'),
             ('What do you need from me to finish this?', 'A budget, the data or a decision. Get it on one page.')])
    + GAP + value('What &ldquo;not sure&rdquo; costs an owner', [
        ('Customers chasing corrected invoices.', 'Your VAT customers need their name and TIN on your invoice to claim input VAT.'),
        ('Hours at every quarter&#8209;end.', 'Reports rebuilt by hand are time your staff lose or your accountant bills.'),
        ('A registration that no longer matches.', 'New branch, new software, same old registration: that is a trip back to your RDO.')], kicker_t='For the owner')
    + GAP + p('Two or more answers came back &ldquo;not sure&rdquo;? Forward this email to your accountant and book 15 minutes with us together.', 0)
    + why_us('reg', 'fields', 'people')
    + offer_line() + button(CTA, BOOK) + TALK + sign(D.SIGN_TEAM),
)

# ---------------------------------------------------------------- 09 CAS or CBA
E['09-technext-email-cas-or-cba'] = dict(
    seg='A + C', send='Tue 12 Jan, 06:00 (A, C)', layout='card', strip=False,
    angle='Education: register the right thing', video='60 sec "CAS or CBA?" explainer (two-column compare)',
    subject='BIR CAS or CBA, know which is yours',
    pre='Two registrations that sound alike and cover different things. The short version, so your team registers the right one. 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='CAS or CBA',
    h1=f'{hl("BIR CAS")} or CBA, know which is&nbsp;yours',
    body=lambda: hi()
    + hook('Half the questions we get start with &ldquo;do we need a CAS or a CBA?&rdquo; The answer depends on one thing: what your system does.')
    + compare(['CBA', 'CAS'], [
        ('What it is', 'Computerised books of accounts', 'A computerised accounting system: your books plus the invoices it issues'),
        ('Fits when', 'Your books are on a computer but invoices are issued another way', 'One system issues your invoices and keeps your books'),
        ('Where you register', 'Your RDO', 'Your RDO'),
        ('E&#8209;invoicing rule', 'CBA users are covered', 'CAS users are covered')])
    + GAP + p('Your accountant or RDO confirms which one applies to you. If the answer is CAS, the system has to be set up before you can print your samples. Getting it right first saves a second trip to your RDO.', 18)
    + value('Changed anything since you registered?', [
        ('Added or closed a branch?', 'Each branch issues its own invoice series.'),
        ('Moved to new software, or a new version?', 'Your registration describes a specific system.'),
        ('Started issuing invoices from the system instead of booklets?', 'That can turn a CBA into a CAS.')], kicker_t='Quick check')
    + SP10 + p('A yes to any of them? Ask your accountant whether your registration needs an update before the next invoice goes out.', 0, 13, 20, MUTED)
    + why_us('reg', 'records', 'keep')
    + offer_line() + button(CTA, BOOK) + TALK + sign(D.SIGN_TEAM),
)

# ---------------------------------------------------------------- 10 proof / how we work
E['10-technext-email-how-we-work'] = dict(
    seg='C, then A', send='Fri 18 Dec, 06:00 (C) &middot; Tue 26 Jan, 06:00 (A)', layout='card', strip=False,
    angle='Trust: who they will work with', video='30 sec team intro: BIR Compliance Experts, Taguig City office (no names)',
    subject='BIR Compliance Experts who advise first, then set up',
    pre='Who you will actually work with, how we work, and what 142 delivered projects taught us. 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='How we work',
    h1=f'{hl("BIR Compliance Experts")} who advise first, then set up',
    body=lambda: hi()
    + hook('Many people who contact us have been burnt once already: a vendor who sold first and asked questions later. We work the other way round.')
    + steps([('Listen', 'We start with how your finance team works today, not with a product demo.'),
             ('Advise', 'We recommend what fits, and say why.'),
             ('Implement', 'Our own BIR Compliance Experts in Taguig City set it up with you, as quick as 5 Days*.'),
             ('Stay', 'We are still here after the set&#8209;up, for the questions that come up at month&#8209;end.')])
    + GAP + value('What changes for your finance team', [
        ('Invoices', 'numbered and locked by the system, per branch.'),
        ('Month&#8209;end', 'reports printed from your records, not rebuilt.'),
        ('Questions', 'answered by the same team that set it up.')], kicker_t='After the set&#8209;up')
    + GAP + stats() + GAP
    + p('On the call, ask us for a walkthrough of projects like yours.', 14)
    + offer_line() + button(CTA, BOOK) + TALK + sign(D.SIGN_TEAM),
)

# ---------------------------------------------------------------- 11 reply 1-2-3 (letter)
E['11-technext-email-reply-1-2-3'] = dict(
    seg='C + D', send='Mon 21 Dec, 06:00 (C, D)', layout='letter', strip=False,
    angle='Re-engage: one-number reply, easy exit', video=None,
    subject='Reply with 1, 2 or 3',
    pre='One number tells us what you need next. 5 Days* BIR CAS Set&#8209;Up.',
    body=lambda: hi()
    + p('You contacted TechNext a while ago, and we never closed the loop. Rather than guess what you need, we will let you choose. Reply with one number:', 18, 16, 26, INK)
    + numbered([('1', f'Yes, let&rsquo;s talk this week about the {OFFER}. We will send you two 15&#8209;minute time slots.'),
                ('2', 'Not yet, but keep me posted. One useful note a month, nothing more.'),
                ('3', 'Not for us. We will close your file and you will not hear from us again.')])
    + p('Or skip the reply and pick a time yourself:', 14, 16, 26)
    + button(CTA, BOOK) + SP14
    + p(f'For context: the BIR EIS (E&#8209;Invoicing) Deadline is {DEC31}, and our set&#8209;up runs as quick as 5 Days* once your data is ready.')
    + p('P.S. Even if you pick 3, check one thing on your invoices: your VAT customers&rsquo; name and TIN. It is the detail we see missing most often, and the one their accountants send back.', 0, 13, 20, MUTED)
    + sign(D.SIGN_TEAM),
)

# ---------------------------------------------------------------- 12 before the holidays (letter)
E['12-technext-email-book-before-the-holidays'] = dict(
    seg='A &middot; not booked yet', send='Tue 22 Dec, 06:00 (A, not booked)', layout='letter', strip=False,
    angle='Urgency: the holidays shrink December', video=None,
    subject='Book now before the holidays close your December',
    pre='Christmas and New Year take a big bite out of the last weeks of the year. 5 Days* BIR CAS Set&#8209;Up.',
    body=lambda: hi()
    + p(f'Short one. The BIR EIS (E&#8209;Invoicing) Deadline is {DEC31}, and between Christmas and the New Year holidays, December has very few full working days left.', 14, 16, 26, INK)
    + p(f'If your set&#8209;up is still open, the time to book is this week, not on the 28th: the slots before the holidays go first. Our {OFFER} can start right after a 15&#8209;minute talk, and your current system stays.')
    + button(CTA, BOOK) + SP14
    + p('Or reply with your mobile number and a good time, and we will set it up for you.')
    + p('Already sorted? Reply &ldquo;sorted&rdquo; and we will stop the reminders.')
    + p('P.S. Before you close for the holidays, write down the last invoice number issued in 2026 at each branch. It is the first thing your accountant asks for in January.', 0, 13, 20, MUTED)
    + sign(D.SIGN_TEAM),
)

# ---------------------------------------------------------------- 13 new year (evergreen)
E['13-technext-email-start-2027-clean-books'] = dict(
    seg='A + C', send='Tue 5 Jan, 06:00 (A, C)', layout='card', strip=False,
    angle='Fresh start: January is the cleanest moment', video=None,
    subject='Start 2027 on one BIR CAS, with clean books',
    pre='New year, new books. If your CAS or CBA still runs on spreadsheets and workarounds, January is the month to sort it. 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='New year, new books',
    h1=f'Start 2027 on {hl("one BIR CAS")}, with clean&nbsp;books',
    body=lambda: hi()
    + hook('January is the one month your books start fresh. It is the cleanest moment to bring your invoices and books onto one system, and to close 2027 the way you start it.')
    + checks(['Invoices issued from the system, in series, per branch.',
              'Books, 2307, SLSP and SAWT printed from the same records.',
              'Your current POS or accounting software connected, not replaced.',
              'Your CAS or CBA registration matched to the system you actually use.'], title='What a clean start looks like')
    + GAP + value('Your January to&#8209;do, with or without us', [
        ('Note the last 2026 invoice number', 'at each branch.'),
        ('Close and back up your 2026 books.', 'They are kept for five years.'),
        ('Prepare the Q4 2307s', 'your suppliers will ask for this month.'),
        ('Confirm your 2027 invoice series', 'per branch, before the first invoice of the year.')], kicker_t='Start of year')
    + why_us('reports', 'reg', 'keep')
    + offer_line() + button(CTA, BOOK) + TALK + sign(D.SIGN_TEAM),
)

STRIP = re.compile(r'<tr><td class="pad" bgcolor="[^"]+" style="[^"]*">\s*<span[^>]*>BIR EIS deadline</span>.*?</td></tr>', re.S)


def build(slug, d):
    h = D.build(slug, d)
    if slug in BN.B:  # header banner under the headline (live text stays the headline; image is support)
        img = (f'<tr><td bgcolor="#F5F8FD" align="center" style="background-color:#F5F8FD;padding:0;font-size:0;line-height:0;">'
               f'<img src="{K.ASSET}/banners/dec09/{slug}-banner.jpg" width="640" alt="{html.escape(BN.B[slug]["alt"])}" '
               f'style="display:block;width:100%;max-width:640px;height:auto;border:0;outline:none;"></td></tr>\n')
        h = h.replace('</h1>\n</td></tr>\n', '</h1>\n</td></tr>\n' + img, 1)
        assert img in h, slug
    if d.get('sub'):  # sub-title under the headline: the one place the deadline is mentioned (owner 3 Dec: mention, never highlight)
        sp = (f'<p class="sub" style="margin:10px 0 0;font-family:Inter,Arial,sans-serif;font-size:16px;line-height:24px;color:#4C4C63;">{d["sub"]}</p>\n')
        h, n = re.subn(r'</h1>\n</td></tr>\n', lambda m: '</h1>\n' + sp + '</td></tr>\n', h, count=1)
        assert n == 1, slug
    if d['layout'] == 'card' and not d['strip']:
        h, n = STRIP.subn('', h)
        assert n == 1, slug
    h, n = re.subn(r'( \.chip\{display:block)', CMP_CSS.replace('\\', '\\\\') + r'\1', h, count=1)  # phone rules for compare()
    assert n == 1, slug
    return unify_hyphens(h)


def text(d):
    t = D.text(d).replace('​', '')
    if not d['strip']:
        t = t.replace('BIR EIS deadline: E-invoicing (EIS) by 31 Dec 2026\n\n', '')
    if d.get('sub'):
        u = K.plain(d['h1']).upper() + '\n'
        assert u in t
        t = t.replace(u, u + K.plain(d['sub']) + '\n', 1)
    return t


def hub(items):
    ORDER = ['01', '02', '03', '08', '05', '06', '07', '10', '11', '12', '13', '09', '04']
    items_by_date = sorted(items, key=lambda it: ORDER.index(it[0][:2]))
    sched = ''.join(f'<tr><td>{html.escape(K.plain(d["send"]))}</td><td><a href="#{s}">{s[:2]}</a></td><td>{html.escape(K.plain(d["subject"]))}</td>'
                    f'<td>{d["seg"]}</td><td>{html.escape(d["angle"])}</td><td>{"Yes: " + html.escape(d["video"]) if d["video"] else "-"}</td></tr>' for s, d in items_by_date)
    cards = ''.join(f'''<section class="card" id="{s}"><div class="meta"><span class="seg">{d["seg"]}</span><span class="when">{d["send"]}</span><span class="ang">{html.escape(d["angle"])}</span></div>
<h2>{s[:2]} &middot; {html.escape(K.plain(d["subject"]))}</h2><p class="pre"><b>Preheader:</b> {html.escape(K.plain(d["pre"]))}</p>
{f'<p class="vid">Video slot (optional): {html.escape(d["video"])}</p>' if d["video"] else ''}
<div class="frames"><iframe src="preview/{s}.html" title="{s} desktop" class="d" loading="lazy"></iframe><iframe src="preview/{s}.html" title="{s} mobile" class="m" loading="lazy"></iframe></div>
<p class="files"><a href="{s}.html">Odoo HTML</a> &middot; <a href="../../text/dec09-all-leads/{s}.txt">Plain text</a></p></section>''' for s, d in items)
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>Email marketing to all leads, Dec 2026</title>
<style>:root{{--ink:#1F1F3D;--body:#4C4C63;--muted:#8888A0;--line:#E7E4E9;--blue:#3167CA;--bg:#F3F5FA}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 Inter,Arial,sans-serif}}
header,main{{max-width:1180px;margin:0 auto;padding:24px 16px 8px}}h1{{font:800 28px/1.2 'Plus Jakarta Sans',Arial,sans-serif;margin:0 0 8px}}
header p{{color:var(--body);margin:0 0 6px;max-width:860px}}
.tbl{{width:100%;border-collapse:collapse;background:#fff;border:1px solid var(--line);border-radius:12px;overflow:hidden;font-size:13px;margin:14px 0}}
.tbl th,.tbl td{{text-align:left;padding:9px 10px;border-bottom:1px solid var(--line);vertical-align:top}}.tbl th{{background:#EAF0FB;color:#1E4691}}
.card{{background:#fff;border:1px solid var(--line);border-radius:16px;padding:22px;margin:18px 0}}
.meta{{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:8px}}.meta span{{font-size:12px;font-weight:600;border-radius:999px;padding:3px 10px}}
.seg{{background:#EAF0FB;color:#1E4691}}.when{{background:#FDF6E9;color:#A96B00}}.ang{{background:#EAF7EF;color:#1D7A46}}
.card h2{{font:800 20px/1.3 'Plus Jakarta Sans',Arial,sans-serif;margin:0 0 4px}}.pre{{color:var(--body);font-size:13px;margin:0 0 8px}}
.vid{{font-size:13px;color:#A96B00;margin:0 0 12px}}.frames{{display:flex;gap:16px;align-items:flex-start}}
iframe{{border:1px solid var(--line);border-radius:12px;background:#F3F5FA}}.d{{width:700px;height:900px;flex:none}}.m{{width:375px;height:900px;flex:none}}
.files a{{color:var(--blue);font-weight:600}}.status{{background:#E6F4EC;color:#1E5E3E;border-radius:10px;padding:10px 14px}}.status a{{color:#1E5E3E;font-weight:700}}.key td:first-child{{width:56px;font-size:15px;color:var(--blue)}}.key .off td{{color:var(--muted)}}.note{{font-size:13px}}@media (max-width:1140px){{.d{{display:none}}.m{{width:100%;max-width:375px}}.tbl{{display:block;overflow-x:auto}}}}</style></head><body>
<header><h1>Email drip for existing leads in Odoo CRM &middot; Dec 2026 to Jan 2027</h1>
<p class="status"><b>Status 9 Dec:</b> all 13 emails are in Odoo as drafts #7&ndash;#19, plus #20 (email 01 for group D). <b>Scheduled:</b> 01 &rarr; A + C (47 leads) Thu 10 Dec 06:00 &middot; 01 &rarr; D (17 businesses) Fri 11 Dec 06:00. Every other send waits for the owner&rsquo;s go. Full plan: <a href="plan/00-technext-email-marketing-plan.html">funnel plan and send checklist</a>.</p>
<table class="tbl key"><tr><th>Group</th><th>Who</th><th>People</th><th>Different emails each lead gets</th></tr><tr><td><b>A</b></td><td>Open leads: New, Contacted or Discovery, no meeting in the last 14 days or coming up</td><td>28</td><td><b>5 in December</b> (01, 03, 05, 07, 12) + 4 in January</td></tr><tr class="off"><td><b>B</b></td><td>Hot deals (Solution Mapping, Proposal, Negotiation) and Won</td><td>21 + 2</td><td>None: Sales one&#8209;to&#8209;one</td></tr><tr><td><b>C</b></td><td>Lost but could come back: no&#8209;show, too small, or lost with no reason</td><td>19</td><td><b>5 in December</b> (01, 02, 06, 10, 11) + 3 in January</td></tr><tr><td><b>D</b></td><td>Lost as &ldquo;Not a prospect&rdquo;: real businesses only (job applicants, individuals, government, vendors, overseas left out)</td><td>17 of 161</td><td><b>3 in December</b> (01, 08, 11)</td></tr></table>
<p class="note">Counts from the 9 Dec check. Before every send the list is filtered again: team and test addresses, bookings, replies and unsubscribes come out. The name field shows as &ldquo;Maria&rdquo; in previews.</p>
<p>Offer in every email: {OFFER}. Hook: BIR EIS (E&#8209;invoicing) deadline, 31 Dec 2026. CTA: {CTA}.</p></header>
<main><table class="tbl"><tr><th>Send (Manila time)</th><th>#</th><th>Subject</th><th>Group</th><th>Value hook</th><th>Video?</th></tr>{sched}</table>
{cards}</main></body></html>
'''


if __name__ == '__main__':
    for d_ in (OUT_P, OUT_T):
        d_.mkdir(parents=True, exist_ok=True)
    bad = 0
    for slug, d in E.items():
        h, t = build(slug, d), text(d)
        (HERE / f'{slug}.html').write_text(h, encoding='utf-8', newline='\n')
        (OUT_P / f'{slug}.html').write_text(D.preview(h), encoding='utf-8', newline='\n')
        (OUT_T / f'{slug}.txt').write_text(t, encoding='utf-8', newline='\n')
        vis = K.plain(re.sub(r'(?s)<style.*?</style>|<!--.*?-->', '', D.preview(h)))
        for pat in D.BANNED:
            for m in re.finditer(pat, vis + ' ' + K.plain(d['subject']) + ' ' + K.plain(d['pre']), re.I):
                bad += 1; print(f'  BANNED {slug}: {pat!r} -> ...{vis[max(0, m.start() - 50):m.end() + 50]}...')
        if re.search(r'[:?]', K.plain(d['subject'])): bad += 1; print(f'  SUBJECT colon/question {slug}')
        n5 = vis.count('5 Days*')
        if n5 < 2 or '5 Days*' not in K.plain(d['pre']): bad += 1; print(f'  LOW 5 DAYS* {slug}: {n5}')
        if D.FIRST not in h: bad += 1; print(f'  NO NAME FIELD {slug}')
        if '/unsubscribe_from_list' not in h: bad += 1; print(f'  NO UNSUB {slug}')
        if ('31 Dec' in K.plain(re.sub(r'(?s)<style.*?</style>', '', h))) and not d['strip'] and slug.startswith(('04', '09', '10', '13')): bad += 1; print(f'  DEADLINE IN EVERGREEN {slug}')
        print(f'{slug}: {len(h.encode()) // 1024} KB, 5 Days* x{n5}, words {len(vis.split())}, subj {len(K.plain(d["subject"]))}c | {K.plain(d["subject"])}')
    (HERE / 'index.html').write_text(hub(list(E.items())), encoding='utf-8', newline='\n')
    print('issues:', bad)
