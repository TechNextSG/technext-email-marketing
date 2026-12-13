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
# Copy v3 (owner 14 Dec, 3rd note): "shock them in the first words ... no boring explanation of the service".
# Pattern: SHOCK line (big, 2-6 words) -> one short sentence -> bold turn -> 3 punchy benefits (bold + max ~5 words) -> 5 Days* line.
FH = B.FH
NOTE3 = note('15 minutes. Online. No charge.')


def shock(t):
    return f'<p style="margin:0 0 8px;{FH}font-size:26px;line-height:32px;font-weight:800;letter-spacing:-0.3px;color:{INK};">{t}</p>'


def turn(t):
    return p(f'<b style="color:{INK};">{t}</b>', 18)


def live(t='Live as quick as 5 Days*. Your system stays.'):
    return p(f'<b style="color:{INK};">{t}</b>', 22)


def C(slug, subject, pre, eyebrow, h1, s, line, tn, items, tail=None, mid=None):
    body = lambda: (shock(s) + p(line, 16, 17, 26, INK) + turn(tn) + (mid() if mid else points(items)) + live(*(tail or ()))
                    + button(CTA, BOOK) + NOTE3)
    return card(slug, subject=subject, pre=pre, eyebrow=eyebrow, h1=h1, body=body)


S = {m: (B.E[m]) for m in B.E}
PRE = {
 '02': 'We hate seeing good work held up by a missing TIN. 5 Days* BIR CAS Set&#8209;Up.',
 '03': 'No more late nights making the numbers agree. 5 Days* BIR CAS Set&#8209;Up.',
 '04': 'Keep the system you know. We close the gaps. 5 Days* BIR CAS Set&#8209;Up.',
 '05': 'One short call, and you will know exactly what to fix. 5 Days* BIR CAS Set&#8209;Up.',
 '06': 'It is almost never the system. 5 Days* BIR CAS Set&#8209;Up.',
 '07': 'Anyone sounds good on a sales call. 5 Days* BIR CAS Set&#8209;Up.',
 '08': 'Invoices right, reports on time, one team to call. 5 Days* BIR CAS Set&#8209;Up.',
 '09': 'Enter every sale once. 5 Days* BIR CAS Set&#8209;Up.',
 '10': 'Expert advisers who listen first and stay. 142 projects delivered. 5 Days* BIR CAS Set&#8209;Up.',
}

E['02-technext-email-pdf-is-not-an-einvoice'] = C('02-technext-email-pdf-is-not-an-einvoice',
    'Your invoices deserve to be paid, not sent back', PRE['02'], 'Invoicing', f'Every invoice right, {hl("the first time")}',
    'Your payment is stuck.', 'All because of one wrong TIN on one invoice.', 'We stop that before it leaves your office.',
    [('Checked before it leaves.', 'Name, TIN, VAT.'), ('In series, every branch.', 'Automatically.'), ('Paid sooner.', 'No more send&#8209;backs.')])

E['03-technext-email-cas-reports-from-one-setup'] = C('03-technext-email-cas-reports-from-one-setup',
    'Imagine going home on time at month&#8209;end', PRE['03'], 'Month&#8209;end', f'Close the month {hl("without the late nights")}',
    '11 PM. Still closing the month.', 'Your team deserves better than that.', 'We give them their evenings back.',
    [('Reports in minutes.', 'Straight from your records.'), ('Numbers that agree.', 'The first time.'), ('Home on time.', 'Every month&#8209;end.')])

E['04-technext-email-keep-your-current-software'] = C('04-technext-email-keep-your-current-software',
    'You never have to start over with us', PRE['04'], 'No system swap', f'Fix the gaps, {hl("keep your system")}',
    'Stop living with the workaround.', 'You do not need a new system. You need the gaps closed.', 'That is exactly what we do.',
    [('Nothing replaced.', 'Your team keeps its tools.'), ('Nothing lost.', 'Every record stays.'), ('Gaps closed.', 'Invoicing and reports, sorted.')])

E['05-technext-email-what-happens-after-you-book'] = card('05-technext-email-what-happens-after-you-book',
    subject='Give us 15 minutes, we will give you clarity', pre=PRE['05'], eyebrow='How it works', h1=f'15 minutes. {hl("A clear plan.")}',
    body=lambda: shock('Something is off. You can feel it.') + p('You just do not know what to fix first.', 16, 17, 26, INK)
    + turn('15 minutes with us, and you will.')
    + steps([('Listen', 'How you work today.'), ('Advise', 'Exactly what to fix.'), ('Set up', 'Done for you, as quick as 5 Days*.')])
    + GAP + button(CTA, BOOK) + note('Prefer a call? Reply with your mobile number.'))

E['06-technext-email-clean-six-records'] = C('06-technext-email-clean-six-records',
    'The real reason set&#8209;ups drag on', PRE['06'], 'For your finance team', f'Clean data, {hl("a set&#8209;up that flies")}',
    'It is not your system. It is your data.', 'Mismatched customer details and missing invoice numbers slow everything down.', 'We clean it with you. Then we move fast.',
    [('Customer TINs matched.', ''), ('Invoice series, no gaps.', ''), ('Balances you can trust.', '')], tail=('Clean data in. Live as quick as 5 Days*.',))

E['07-technext-email-einvoicing-provider-questions'] = C('07-technext-email-einvoicing-provider-questions',
    'We will still pick up in December', PRE['07'], 'Before you sign', f'Who picks up {hl("when it goes wrong")}',
    'Friday. 5 PM. An invoice error.', 'Who picks up? With most providers, nobody.', 'With us, our own expert advisers do.',
    [('A named team.', 'Not a ticket queue.'), ('Your software stays.', 'We connect to it.'), ('Here in December.', 'When it matters most.')],
    tail=('Before and after your 5 Days* BIR CAS Set&#8209;Up.',))

E['08-technext-email-owner-four-questions'] = C('08-technext-email-owner-four-questions',
    'You deserve a back office that looks after you', PRE['08'], 'For business owners', f'A back office {hl("you never chase")}',
    'You should not have to ask twice.', 'Invoices out? Reports ready? Every month, the same chase.', 'We end the chase.',
    [('Invoices right.', 'First time.'), ('Reports ready.', 'When you need them.'), ('One team.', 'One call.')])

E['09-technext-email-cas-or-cba'] = C('09-technext-email-cas-or-cba',
    'Win back the hours lost to typing it twice', PRE['09'], 'One system', f'Enter it once. {hl("Done everywhere.")}',
    'Typed once. Typed again. Checked again.', 'Every repeat is a mistake waiting to happen.', 'Enter it once. We connect the rest.',
    [('One entry.', 'It flows everywhere.'), ('Five years of records.', 'One place.'), ('Ready for your auditor.', 'Any day.')])

E['10-technext-email-how-we-work'] = card('10-technext-email-how-we-work',
    subject='No pitch, just people who stay', pre=PRE['10'], eyebrow='How we work', h1=f'{hl("Expert advisers")} who solve, not sell',
    body=lambda: shock('Tired of being sold to?') + p('Big promises, long projects, then silence after go&#8209;live.', 16, 17, 26, INK)
    + turn('We listen first. And we stay.')
    + steps([('Listen', 'How you work today.'), ('Advise', 'What fits, and why.'), ('Implement', 'As quick as 5 Days*.'), ('Stay', 'Every month&#8209;end.')])
    + GAP + B.stats() + GAP + button(CTA, BOOK) + NOTE3)

E['11-technext-email-reply-1-2-3'] = letter('11-technext-email-reply-1-2-3',
    subject='Just one number, and we will take it from here', pre='Reply 1, 2 or 3. That is all it takes. 5 Days* BIR CAS Set&#8209;Up.',
    body=lambda: shock('One number. That is all we need.') + p('Reply with:', 12, 16, 26, INK)
    + B.numbered([('1', f'Let&rsquo;s talk this week about the {OFFER}.'), ('2', 'Not yet. One useful note a month.'), ('3', 'Not for us. Close my file.')])
    + p('Or pick a time:', 14) + button(CTA, BOOK) + B.SP14)

E['12-technext-email-book-before-the-holidays'] = letter('12-technext-email-book-before-the-holidays',
    subject='Before the holidays, let us take this off your plate', pre='Slots before Christmas go first. 5 Days* BIR CAS Set&#8209;Up.',
    body=lambda: shock('December is almost gone.') + p('Holidays, year&#8209;end, and very few working days left.', 14, 16, 26, INK)
    + p(f'Book this week. Slots before Christmas go first, and our {OFFER} starts right after a 15&#8209;minute call.')
    + button(CTA, BOOK) + B.SP14 + p('Already sorted? Reply &ldquo;sorted&rdquo;.', 0))

E['13-technext-email-start-2027-clean-books'] = C('13-technext-email-start-2027-clean-books',
    'Let 2027 be the year it finally gets easy', 'Leave the corrections and late month&#8209;ends in 2026. 5 Days* BIR CAS Set&#8209;Up.',
    'New year, new books', f'Start 2027 {hl("with a clean slate")}',
    'Leave 2026&rsquo;s headaches in 2026.', 'Corrections, late month&#8209;ends, reports that will not agree. January is your clean break.', 'Start 2027 right, with us.',
    [('Clean series.', 'From the first sale.'), ('Reports that agree.', 'Every month.'), ('Your software stays.', 'Nothing lost.')])


import importlib.util as _u  # new 14 Dec banners for 02-09 (10 + 13 keep the 9 Dec ones)
_sp = _u.spec_from_file_location('bn14', HERE / 'banners' / 'build_banners_dec14.py'); BN14 = _u.module_from_spec(_sp); _sp.loader.exec_module(BN14)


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
        (HERE / f'{slug}.html').write_text(h, encoding='utf-8', newline='\n')
        (OUT_P / f'{slug}.html').write_text(D.preview(h), encoding='utf-8', newline='\n')
        (OUT_O / f'{slug}.html').write_text(odoo_body(h), encoding='utf-8', newline='\n')
        (OUT_T / f'{slug}.txt').write_text(t, encoding='utf-8', newline='\n')
        man.append({'file': f'{slug}.html', 'num': slug[:2], 'subject': K.plain(d['subject']), 'preview': K.plain(d['pre'])})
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
