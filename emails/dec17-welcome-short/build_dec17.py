# TechNext WELCOME series in the SHORT format (17 Dec 2026). Replaces dec11-welcome W1-W3 in the 5-day nurture
# (lead nurture flowchart page 02: day 1 W1, day 3 W2, day 5 W3 with the reply 1, 2 or 3 line).
# Owner notes carried over from the 14 Dec short drip: struggle hook -> bold turn -> three benefits -> one quick check
# -> offer line -> button. Team sign-off only (no staff names). Evergreen: no deadline date, so it runs in any month.
# Shell, type scale, banners-under-headline and audit rules come from ../dec14-short/build_dec14.py.
# Usage: python build_dec17.py -> NN-*.html, preview/, odoo/ (Odoo-ready bodies), text/dec17-welcome-short/
import html, json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'dec14-short'))
import build_dec14 as S  # noqa: E402
B, D, K = S.B, S.D, S.K
sys.path.insert(0, str(HERE / 'banners'))
import build_banners_dec17 as BN  # noqa: E402

ROOT = HERE.parent.parent
OUT_P, OUT_O, OUT_T = HERE / 'preview', HERE / 'odoo', ROOT / 'text/dec17-welcome-short'
INK, OFFER, CTA, BOOK = S.INK, S.OFFER, S.CTA, S.BOOK
p, hl, button, steps, turn, points, tip, NOTE3, hi, sign = S.p, S.hl, S.button, S.steps, S.turn, S.points, S.tip, S.NOTE3, S.hi, S.sign

D.WHY_YOU = ('You are receiving this because you contacted TechNext through our website, booking page, ads, email or a referral. '
             'Not relevant any more? Unsubscribe below and we will stop.')


def card(seg, send, angle, subject, pre, eyebrow, h1, body):
    return dict(seg=seg, send=send, layout='card', strip=False, angle=angle, video=None,
                subject=subject, pre=pre, eyebrow=eyebrow, h1=h1, body=lambda f=body: hi() + f() + sign(D.SIGN_TEAM))


E = {}

E['01-technext-email-welcome-15-minute-plan'] = card(
    'Every new lead, not booked', 'Day 1 (day 0 = Odoo auto-reply)', 'Welcome: one small next step, with a plan',
    'Welcome to TechNext, here is your 15&#8209;minute plan',
    'One short call, three things to have ready, and a clear plan. 5 Days* BIR CAS Set&#8209;Up.',
    'Welcome', f'Thanks for getting in touch. {hl("Here is what happens next.")}',
    lambda: p('You contacted us because something in your invoicing, books or BIR reports takes more time than it should.', 14)
    + p('Invoices come back, month&#8209;end runs late, or nobody is quite sure what the set&#8209;up needs. That is exactly what we sort out.', 16)
    + turn('The next step is a 15&#8209;minute talk with an expert adviser.')
    + points([('We listen first.', 'How you invoice, keep your books and report today, branch by branch.'),
              ('You get a plain answer.', 'What your set&#8209;up needs, what we need from you and what stays with your accountant.'),
              ('Your software stays.', 'We connect to the POS or accounting software your team already knows.')])
    + tip('one recent invoice, your branches and their invoice series, and the names of the software you use. That is all we need.', 'Before the call, have ready:')
    + p(f'If it fits, our <b style="color:{INK};">{OFFER}</b> starts right after the call, as quick as 5 Days* once your data is ready.', 22)
    + button(CTA, BOOK) + NOTE3)

E['02-technext-email-welcome-three-questions'] = card(
    'New leads not booked yet', 'Day 3', 'Clarity: does BIR e-invoicing cover us?',
    'Three questions that tell you if BIR e&#8209;invoicing covers you',
    'Five minutes with your accountant and you know where you stand. 5 Days* BIR CAS Set&#8209;Up.',
    'BIR e&#8209;invoicing check', f'Three questions that {hl("settle it")}',
    lambda: p('Most businesses that contact us ask the same thing first: does the BIR e&#8209;invoicing rule cover us? The answers online rarely agree.', 14)
    + p('Guessing costs you either way. Prepare too late, or spend on a set&#8209;up you did not need.', 16)
    + turn(f'Under {B.LAW}, three questions settle it.')
    + steps([('Do you use a CAS or a CBA?', 'A registered computerised accounting system or computerised books of accounts means you are covered.'),
             ('Are you a large taxpayer?', 'Taxpayers under the Large Taxpayers Service are covered.'),
             ('Do you sell online?', 'E&#8209;commerce sellers are covered. Micro taxpayers are exempt.')]) + B.SP10
    + tip('a yes to any of them means the question is how, not if. Your accountant or RDO confirms your status; we never decide that for you.', 'Then:')
    + p(f'Covered? Our <b style="color:{INK};">{OFFER}</b> sets up your invoices, books and reports the right way, and your current system stays.', 22)
    + button(CTA, BOOK) + NOTE3)

E['03-technext-email-welcome-six-records'] = card(
    'New leads not booked yet', 'Day 5', 'Useful work today, then one reply: 1, 2 or 3',
    'Six records to clean this week, then one reply',
    'The fastest set&#8209;ups start with clean data. Then reply 1, 2 or 3. 5 Days* BIR CAS Set&#8209;Up.',
    'For your finance team', f'Six records to {hl("clean this week")}',
    lambda: p('Every slow set&#8209;up we see has the same cause. Not the system. The data.', 14)
    + p('Customer details that do not match, gaps in invoice numbers and opening balances nobody fully trusts.', 16)
    + turn('Sort these six this week, with or without us.')
    + steps([('Customer TINs and names', 'Matched to each customer&rsquo;s BIR registration.'),
             ('Customer addresses', 'Complete registered addresses for everyone you invoice.'),
             ('Invoice series per branch', 'One series each, with no gaps.'),
             ('Chart of accounts', 'Only the accounts you use, with VAT accounts clear.'),
             ('Opening balances', 'Reconciled to your last closed month.'),
             ('Products and services', 'The right VAT on each: 12%, zero&#8209;rated or exempt.')]) + B.SP10
    + p(f'Clean data is what makes as quick as 5 Days* possible. When you are ready, <b style="color:{INK};">reply with one number:</b>', 14)
    + B.numbered([('1', f'Yes, let&rsquo;s talk this week about the {OFFER}. We will send you two 15&#8209;minute time slots.'),
                  ('2', 'Not yet, but keep me posted. One useful note a month, nothing more.'),
                  ('3', 'Not for us. We will close your file and you will not hear from us again.')])
    + p('Or skip the reply and pick a time yourself:', 14) + button(CTA, BOOK) + NOTE3)


def build(slug, d):
    h = B.build(slug, d)  # dec09 shell (no banner: these slugs are new)
    img = (f'<tr><td bgcolor="#F5F8FD" align="center" style="background-color:#F5F8FD;padding:0;font-size:0;line-height:0;">'
           f'<img src="{K.ASSET}/banners/dec17/{slug}-banner.jpg" width="640" alt="{html.escape(BN.B[slug]["alt"])}" '
           f'style="display:block;width:100%;max-width:640px;height:auto;border:0;outline:none;"></td></tr>\n')
    h = h.replace('</h1>\n</td></tr>\n', '</h1>\n</td></tr>\n' + img, 1)
    assert img in h, slug
    return h


if __name__ == '__main__':
    for d_ in (OUT_P, OUT_O, OUT_T):
        d_.mkdir(parents=True, exist_ok=True)
    bad, man = 0, []
    for slug, d in E.items():
        h, t = build(slug, d), B.text(d)
        (HERE / f'{slug}.html').write_text(h, encoding='utf-8', newline='\n')
        (OUT_P / f'{slug}.html').write_text(D.preview(h), encoding='utf-8', newline='\n')
        (OUT_O / f'{slug}.html').write_text(S.odoo_body(h), encoding='utf-8', newline='\n')
        (OUT_T / f'{slug}.txt').write_text(t, encoding='utf-8', newline='\n')
        man.append({'file': f'{slug}.html', 'num': 'W' + slug[1], 'send': d['send'], 'subject': K.plain(d['subject']), 'preview': K.plain(d['pre'])})
        vis = K.plain(re.sub(r'(?s)<style.*?</style>|<!--.*?-->', '', D.preview(h)))
        words = len(K.plain(re.sub(r'<[^>]+>', ' ', d['body']())).split())
        for pat in D.BANNED:
            for m in re.finditer(pat, vis + ' ' + K.plain(d['subject']) + ' ' + K.plain(d['pre']), re.I):
                bad += 1; print(f'  BANNED {slug}: {pat!r} -> ...{vis[max(0, m.start() - 50):m.end() + 50]}...')
        if re.search(r'[:?]', K.plain(d['subject'])): bad += 1; print(f'  SUBJECT colon/question {slug}')
        if vis.count('5 Days*') < 2 or '5 Days*' not in K.plain(d['pre']): bad += 1; print(f'  LOW 5 DAYS* {slug}')
        if re.search(r'jeric|neil', h, re.I): bad += 1; print(f'  STAFF NAME {slug}')
        if re.search(r'31 Dec|December 31|\b202[67]\b', re.sub(r'\d+-202[67]', '', vis)): bad += 1; print(f'  DATE IN EVERGREEN {slug}')
        if '—' in vis: bad += 1; print(f'  EM DASH {slug}')
        print(f'W{slug[1]}: body {words} words | {K.plain(d["subject"])}')
    (OUT_O / 'manifest.json').write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding='utf-8')
    print('issues:', bad)
