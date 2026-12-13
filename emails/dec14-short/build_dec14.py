# TechNext all-leads drip, SHORT version (owner 14 Dec 2026):
#   "less text as much as possible ... not focus on BIR, but TechNext services and value we can give the client ...
#    more professional, engaging".
# Same emails 02-13 as dec09-all-leads (same slugs, banners, Odoo drafts #8-#19, segments and send dates); copy cut to
# ~60-110 words: greeting, two-sentence hook, three value points (or steps), one offer line, button, sign-off.
# Shell, type scale and helpers come from the 14 Dec unify pass in ../dec09-all-leads/build_dec09.py.
# Copy v2 14 Dec: struggle hook -> bold pivot -> 3 strong benefits (owner: 'not compelling... hook on their struggle').
# Usage: python build_dec14.py -> NN-*.html, preview/, odoo/ (Odoo-ready bodies), text/dec14-short/
import html, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'dec09-all-leads'))
import build_dec09 as B  # noqa: E402
D, K = B.D, B.K
ROOT = HERE.parent.parent
OUT_P, OUT_O, OUT_T = HERE / 'preview', HERE / 'odoo', ROOT / 'text/dec14-short'
INK, BLUE, BODY, MUTED, FB = B.INK, B.BLUE, B.BODY, B.MUTED, B.FB
OFFER, CTA, BOOK = B.OFFER, B.CTA, B.BOOK
p, hi, hl, button, steps, note, sign, GAP = B.p, B.hi, B.hl, B.button, B.steps, B.note, B.sign, B.GAP


def steps(items, _s=B.steps):
    """Audit 14 Dec: numbered-list text at 15/24, same as the tick lists."""
    h = _s(items)
    n = h.count('font-size:14px;line-height:22px;color:')
    assert n == len(items), n
    return h.replace('font-size:14px;line-height:22px;color:', 'font-size:15px;line-height:24px;color:')

NOTE = note('15 minutes, online, at no charge. Your current system stays.')


def hook(t):
    return p(t, 18, 18, 27, INK)


def points(items):
    """Three value points: blue tick, bold lead, one short line."""
    rows = ''.join(f'<tr><td width="28" valign="top" style="padding:0 0 12px 0;{FB}font-size:15px;line-height:24px;font-weight:700;color:{BLUE};">&#10003;</td>'
                   f'<td valign="top" style="padding:0 0 12px 0;{FB}font-size:15px;line-height:24px;color:{BODY};"><b style="color:{INK};">{b}</b>{(" " + t) if t else ""}</td></tr>'
                   for b, t in items)
    return f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{rows}</table>' + B.SP10


def offer(t=None):
    return p(t or f'Our <b style="color:{INK};">{OFFER}</b> gets you there, as quick as 5 Days* once your data is ready.', 22)


def _mk(slug, layout, d):
    src = B.E[slug]
    f = d.pop('body')
    out = dict(seg=src['seg'], send=src['send'], layout=layout, strip=False, angle=src.get('angle'), video=src.get('video'), **d)
    out['body'] = lambda f=f: hi() + f() + sign(D.SIGN_TEAM)
    return out


def card(slug, **d):
    return _mk(slug, 'card', d)


def letter(slug, **d):
    return _mk(slug, 'letter', d)


E = {}
# Copy v4 (owner 14 Dec, 4th note: "why content getting too much shorter ... didn't give proper content"):
# shock opener in normal body text -> what the struggle costs -> bold turn -> 3 benefits with a full sentence each
# -> one "Quick check" the reader can use today (real value) -> what our 5 Days* set-up gives them -> button. ~130-150 words.
FH = B.FH
NOTE3 = note('15 minutes, online, at no charge.')


def turn(t):
    return p(f'<b style="color:{INK};">{t}</b>', 18)


def tip(t, label='Quick check:'):
    return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 22px 0;"><tr>'
            f'<td style="background-color:#EAF0FB;border-left:3px solid {BLUE};border-radius:8px;padding:12px 14px;{FB}font-size:14px;line-height:22px;color:{BODY};">'
            f'<b style="color:{INK};">{label}</b> {t}</td></tr></table>')


OFF = f'Our <b style="color:{INK};">{OFFER}</b> puts this in place, and your current system stays.'


def C(slug, subject, pre, eyebrow, h1, p1, p2, tn, items=None, chk=None, off=OFF, mid=None):
    body = lambda: (p(p1, 14) + p(p2, 16) + turn(tn) + (mid() if mid else points(items)) + ((tip(chk[1], chk[0]) if isinstance(chk, tuple) else tip(chk)) if chk else '')
                    + p(off, 22) + button(CTA, BOOK) + NOTE3)
    return card(slug, subject=subject, pre=pre, eyebrow=eyebrow, h1=h1, body=body)


E['02-technext-email-pdf-is-not-an-einvoice'] = C('02-technext-email-pdf-is-not-an-einvoice',
    'Work with TechNext and consider your invoicing sorted', 'We hate seeing good work held up by a missing TIN. 5 Days* BIR CAS Set&#8209;Up.',
    'Invoicing', f'Every invoice right, {hl("the first time")}',
    'Your payment is stuck. Not because the work was wrong, but because one invoice had a wrong TIN, a missing customer name or VAT that was not shown on its own line.',
    'So it comes back. Your team fixes it, sends it again and waits again. Multiply that by every branch, every month.',
    'We set up your invoicing so this stops at the source.',
    [('Checked before it leaves.', 'Customer name, TIN and VAT are in place before any invoice is sent.'),
     ('Numbers that never clash.', 'Every branch issues from its own series, with no duplicates and no gaps.'),
     ('Paid sooner.', 'Clean invoices get approved, not sent back.')],
    'Pull your last invoice to a VAT&#8209;registered customer. If their name and TIN are missing, their accountant cannot claim the input VAT, and it comes back to you.')

E['03-technext-email-cas-reports-from-one-setup'] = C('03-technext-email-cas-reports-from-one-setup',
    'We automate your month&#8209;end reports, your team goes home on time', 'No more late nights making the numbers agree. 5 Days* BIR CAS Set&#8209;Up.',
    'Month&#8209;end', f'Close the month {hl("without the late nights")}',
    '11 PM. Still closing the month. Sales re&#8209;keyed, supplier bills chased and reports that refuse to agree until someone finds the one missing entry.',
    'It happens every month, and it usually rests on one or two people who cannot afford a day off.',
    'We give your team their evenings back.',
    [('Reports on demand.', 'Books of accounts, 2307, SLSP and SAWT print from the records you already keep.'),
     ('Numbers that agree.', 'Every report reads from one set of records, so nothing is matched by hand.'),
     ('No single point of failure.', 'Month&#8209;end no longer waits for the one person who knows how it works.')],
    '2307s come from paying your suppliers. If those payments are not recorded in one place, the forms take hours to rebuild every quarter.')

E['04-technext-email-keep-your-current-software'] = C('04-technext-email-keep-your-current-software',
    'We set up your BIR CAS without replacing your system', 'Keep the system you know. We close the gaps around it. 5 Days* BIR CAS Set&#8209;Up.',
    'No system swap', f'Fix the gaps, {hl("keep your system")}',
    'Stop living with the workaround. Your system mostly works, so the gaps get patched with extra steps, side lists and someone checking twice.',
    'Replacing everything feels like months of disruption, retraining and lost history, so the workarounds stay.',
    'You do not need a new system. You need the gaps closed.',
    [('Nothing replaced.', 'We connect to the POS or accounting software your team already knows.'),
     ('Nothing lost.', 'Years of sales history stay exactly where they are.'),
     ('Gaps closed properly.', 'Invoicing, books and reports set up the right way, around what you already run.')],
    'List every step your team does by hand after an invoice is issued. Each one is a gap we can close.')

E['05-technext-email-what-happens-after-you-book'] = C('05-technext-email-what-happens-after-you-book',
    'Give TechNext 15 minutes, leave with your BIR CAS plan', 'One short call, and you will know exactly what to fix. 5 Days* BIR CAS Set&#8209;Up.',
    'How it works', f'15 minutes. {hl("A clear plan.")}',
    'Something is off, and you can feel it. Invoices come back, month&#8209;end drags and nobody can say exactly where it goes wrong.',
    'The hardest part is not fixing it. It is knowing what to fix first, and what it will take.',
    '15 minutes with an expert adviser, and you will know.',
    mid=lambda: steps([('Listen', 'We ask how you invoice, record and report today, branch by branch.'),
                       ('Advise', 'We tell you exactly what to fix, in what order, and why.'),
                       ('Set up', 'Our own experts do the work, as quick as 5 Days*, with your current software kept.')]) + B.SP10,
    chk='Bring one recent invoice, the names of the software you use and how many branches issue invoices. That is all we need.',
    off='No slides and no hard sell. Prefer a phone call? Reply with your mobile number and a good time.')

E['06-technext-email-clean-six-records'] = C('06-technext-email-clean-six-records',
    'We clean your data and set up your BIR CAS fast', 'It is almost never the system. Here is what we clean up with you first. 5 Days* BIR CAS Set&#8209;Up.',
    'For your finance team', f'Clean data, {hl("a set&#8209;up that flies")}',
    'It is not your system. It is your data. Customer details that do not match, invoice numbers with gaps and opening balances nobody fully trusts.',
    'These three slow down every set&#8209;up we see, no matter how good the system is.',
    'We clean them up with you, then we move fast.',
    [('Customer names and TINs.', 'Matched to each customer&rsquo;s registration, so every invoice goes out right.'),
     ('Invoice series per branch.', 'One clean series each, with no gaps or duplicates.'),
     ('Opening balances.', 'Reconciled to your last closed month, so your first month starts on solid ground.')],
    'Sort your customer list by TIN. Blanks and duplicates are the first thing to fix.',
    off=f'With clean data in, our <b style="color:{INK};">{OFFER}</b> runs as quick as 5 Days*.')

E['07-technext-email-einvoicing-provider-questions'] = C('07-technext-email-einvoicing-provider-questions',
    'TechNext picks up when your invoicing goes wrong', 'Anyone sounds good on a sales call. Here is how to know who stays. 5 Days* BIR CAS Set&#8209;Up.',
    'Before you sign', f'Who picks up {hl("when it goes wrong")}',
    'Friday. 5 PM. An invoice error, and a customer waiting. You call your provider and get a ticket number and a reply on Monday.',
    'Every partner sounds good on the sales call. The real test comes after go&#8209;live, at month&#8209;end and in the last week of December.',
    'Ask any partner these three questions before you sign.',
    mid=lambda: steps([('Who fixes an invoice error?', 'You want a named team, not a ticket queue.'),
                       ('What do you connect to?', 'Your current software should stay.'),
                       ('Who answers in the last week of December?', 'Year&#8209;end is when support matters most.')]) + B.SP10,
    chk=('Our answers:', 'our own expert advisers in Taguig City fix it, your current software stays, and yes, we pick up in the last week of December.'),
    off=f'Our <b style="color:{INK};">{OFFER}</b> comes with that team, before and after go&#8209;live.')

E['08-technext-email-owner-four-questions'] = C('08-technext-email-owner-four-questions',
    'TechNext takes your back office off your desk', 'Invoices right, reports on time, one team to call. 5 Days* BIR CAS Set&#8209;Up.',
    'For business owners', f'A back office {hl("you never chase")}',
    'You should not have to ask twice. Did the invoices go out right? Are the reports ready? Is month&#8209;end done?',
    'Every month, the same questions and the same chase, and your time goes into your back office instead of your business.',
    'We take that off your desk.',
    [('Invoices right first time.', 'Checked before they leave, so customers stop sending them back.'),
     ('Reports ready when you need them.', 'Printed from your records, not rebuilt at the last minute.'),
     ('One team to call.', 'Our expert advisers set it up and stay with you after go&#8209;live.')],
    'Ask your team one question: how many invoices came back last month? That number is your hidden cost.')

E['09-technext-email-cas-or-cba'] = C('09-technext-email-cas-or-cba',
    'We connect your invoices, books and reports into one system', 'Enter every sale once and watch it land everywhere it should. 5 Days* BIR CAS Set&#8209;Up.',
    'One system', f'Enter it once. {hl("Done everywhere.")}',
    'Typed once. Typed again. Checked again. The same sale goes into one tool, then into your books, then gets checked again at month&#8209;end.',
    'Every repeat is a chance for a mistake, and an afternoon your team never gets back.',
    'Enter it once. We connect the rest.',
    [('One entry.', 'Every sale flows to your books and reports automatically.'),
     ('Five years in one place.', 'Every invoice and entry is kept, ready when your accountant or auditor asks.'),
     ('Registered the right way.', 'We match your registration to the system you actually run, set up right the first time.')],
    'Your books and records are kept for five years. If they live in three places, finding one invoice takes far longer than it should.')

E['10-technext-email-how-we-work'] = card('10-technext-email-how-we-work',
    subject='142 projects delivered by TechNext, yours is next', pre='Expert advisers who listen first, deliver, and are still here at month&#8209;end. 142 projects delivered. 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='How we work', h1=f'{hl("Expert advisers")} who solve, not sell',
    body=lambda: p('Tired of being sold to? Big promises, a long project and a team that disappears the moment it goes live.', 14)
    + p('Many businesses that call us have been through it at least once.', 16)
    + turn('We work the other way round: we listen first, and we stay.')
    + steps([('Listen', 'How your team invoices, records and reports today.'), ('Advise', 'What fits your business, and why, in plain terms.'),
             ('Implement', 'Our own experts set it up, as quick as 5 Days*.'), ('Stay', 'Here for every month&#8209;end question after go&#8209;live.')])
    + GAP + B.stats() + GAP + button(CTA, BOOK) + NOTE3)

E['11-technext-email-reply-1-2-3'] = letter('11-technext-email-reply-1-2-3',
    subject='One reply and we start your 5 Days* BIR CAS Set&#8209;Up', pre='Reply 1, 2 or 3. That is all it takes. 5 Days* BIR CAS Set&#8209;Up.',
    body=lambda: p('You contacted TechNext a while ago. If invoices still come back, month&#8209;end still runs late or reports still need rebuilding, one reply gets it moving.', 14)
    + p('Reply with one number:', 14, 16, 26, INK)
    + B.numbered([('1', f'Yes, let&rsquo;s talk this week about the {OFFER}. We will send you two 15&#8209;minute time slots.'),
                  ('2', 'Not yet, but keep me posted. One useful note a month, nothing more.'),
                  ('3', 'Not for us. We will close your file and you will not hear from us again.')])
    + p('Or skip the reply and pick a time yourself:', 14) + button(CTA, BOOK) + B.SP14
    + B.muted('P.S. Even if you pick 3, check one thing: your VAT customers&rsquo; name and TIN on your invoices. It is the detail we see missing most often.'))

E['12-technext-email-book-before-the-holidays'] = letter('12-technext-email-book-before-the-holidays',
    subject='Book before Christmas, we start your 5 Days* BIR CAS Set&#8209;Up', pre='Slots before Christmas go first. Book yours this week. 5 Days* BIR CAS Set&#8209;Up.',
    body=lambda: p('December is almost gone. Between year&#8209;end reports, holiday leave and very few working days, the last weeks of the year disappear fast.', 14)
    + p(f'If your set&#8209;up is still open, book this week. Slots before Christmas go first, and our {OFFER} can start right after a 15&#8209;minute call, with your current system kept.')
    + button(CTA, BOOK) + B.SP14
    + p('Prefer a call? Reply with your mobile number and a good time. Already sorted? Reply &ldquo;sorted&rdquo; and we will stop the reminders.')
    + B.muted('P.S. Before you close for the holidays, write down the last invoice number issued in 2026 at each branch. It is the first thing your accountant asks for in January.'))

E['13-technext-email-start-2027-clean-books'] = C('13-technext-email-start-2027-clean-books',
    'Start 2027 with your BIR CAS set up by TechNext', 'Leave the corrections and late month&#8209;ends in 2026. We will help you start clean. 5 Days* BIR CAS Set&#8209;Up.',
    'New year, new books', f'Start 2027 {hl("with a clean slate")}',
    'Leave 2026&rsquo;s headaches in 2026. The invoice corrections, the late month&#8209;ends, the reports that would not agree.',
    'January is the one month your books start fresh. It is the cleanest moment to change how you work.',
    'We set you up to start 2027 right.',
    [('Invoices in series from the first sale.', 'Every branch, every invoice, numbered and locked from day one.'),
     ('Reports from the same records.', 'No rebuild at month&#8209;end, all year.'),
     ('Your current software connected.', 'Nothing replaced, nothing lost.')],
    'Back up your 2026 books before your first January sale. It is the one copy you cannot rebuild later.')


import importlib.util as _u  # new 14 Dec banners for 02-09 (10 + 13 keep the 9 Dec ones)
_sp = _u.spec_from_file_location('bn14', HERE / 'banners' / 'build_banners_dec14.py'); BN14 = _u.module_from_spec(_sp); _sp.loader.exec_module(BN14)


NAME = {  # audit 14 Dec: file names follow each email's own topic
    '02': 'invoices-right-first-time', '03': 'month-end-without-late-nights', '04': 'keep-your-system', '05': '15-minute-plan',
    '06': 'clean-data-fast-set-up', '07': 'who-picks-up', '08': 'back-office-off-your-desk', '09': 'enter-it-once',
    '10': 'how-we-work', '11': 'reply-1-2-3', '12': 'book-before-christmas', '13': 'start-2027-clean'}


def fname(slug):
    return f'{slug[:2]}-technext-email-{NAME[slug[:2]]}'


def build(slug, d):
    h = B.build(slug, d)
    if slug in BN14.B:
        old = f'banners/dec09/{slug}-banner.jpg'
        assert h.count(old) == 1, slug
        h = h.replace(old, f'banners/dec14/{slug}-banner.jpg')
        h, n = re.subn(r'(banners/dec14/' + re.escape(slug) + r'-banner\.jpg" width="640" alt=")[^"]*"', lambda m: m.group(1) + html.escape(BN14.B[slug]['alt']) + '"', h)
        assert n == 1, slug
    return h

def odoo_body(h):
    """Same Odoo clean-up as ../dec09-all-leads/build_odoo.py."""
    style = re.sub(r"\s*@import url\([^)]*\);", '', re.search(r'<style>(.*?)</style>', h, re.S).group(1))
    body = re.search(r'<body[^>]*>(.*)</body>', h, re.S).group(1)
    body, n = re.subn(r'\s*<div style="display:none;max-height:0;[^"]*">.*?</div>', '', body, count=1, flags=re.S)
    assert n == 1
    body, n = re.subn(r'<a href="(https://technext\.asia/)"><img ([^>]*logo-blue-on-white[^>]*)></a>',
                      r'<a href="\1" style="text-decoration:none;font-size:0;line-height:0;color:#FFFFFF;">TechNext<img \2></a>', body, count=1)
    assert n == 1
    return f'<style>{style}</style>\n\n\n\n<body>{body}</body>'


if __name__ == '__main__':
    for d_ in (OUT_P, OUT_O, OUT_T):
        d_.mkdir(parents=True, exist_ok=True)
    bad, man = 0, []
    for slug, d in E.items():
        h, t = build(slug, d), B.text(d)
        (HERE / f'{fname(slug)}.html').write_text(h, encoding='utf-8', newline='\n')
        (OUT_P / f'{fname(slug)}.html').write_text(D.preview(h), encoding='utf-8', newline='\n')
        (OUT_O / f'{fname(slug)}.html').write_text(odoo_body(h), encoding='utf-8', newline='\n')
        (OUT_T / f'{fname(slug)}.txt').write_text(t, encoding='utf-8', newline='\n')
        man.append({'file': f'{fname(slug)}.html', 'num': slug[:2], 'subject': K.plain(d['subject']), 'preview': K.plain(d['pre'])})
        vis = K.plain(re.sub(r'(?s)<style.*?</style>|<!--.*?-->', '', D.preview(h)))
        body_words = len(K.plain(re.sub(r'<[^>]+>', ' ', d['body']())).split())
        for pat in D.BANNED:
            for m in re.finditer(pat, vis + ' ' + K.plain(d['subject']) + ' ' + K.plain(d['pre']), re.I):
                bad += 1; print(f'  BANNED {slug}: {pat!r} -> ...{vis[max(0, m.start() - 50):m.end() + 50]}...')
        if re.search(r'[:?]', K.plain(d['subject'])): bad += 1; print(f'  SUBJECT colon/question {slug}')
        if vis.count('5 Days*') < 2 or '5 Days*' not in K.plain(d['pre']): bad += 1; print(f'  LOW 5 DAYS* {slug}')
        if re.search(r'jeric', h, re.I): bad += 1; print(f'  JERIC {slug}')
        if slug[:2] in ('04', '09', '10', '13') and '31 Dec' in vis: bad += 1; print(f'  DEADLINE IN EVERGREEN {slug}')
        old = len(K.plain(re.sub(r'<[^>]+>', ' ', B.E[slug]['body']())).split())
        print(f'{slug[:2]}: body {body_words} words (was {old}), BIR x{vis.count("BIR") - 3} | {K.plain(d["subject"])}')
    import json
    (OUT_O / 'manifest.json').write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding='utf-8')
    print('issues:', bad)
