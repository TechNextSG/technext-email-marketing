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
                   f'<td valign="top" style="padding:0 0 12px 0;{FB}font-size:15px;line-height:24px;color:{BODY};"><b style="color:{INK};">{b}</b> {t}</td></tr>'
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
# Copy v2 (owner 14 Dec, 2nd note): hook on the reader's STRUGGLE in their own words, then show the service with confidence.
# No Excel/spreadsheet wording. Still inside the house rules: no guarantees, no fixed price, never "free", 5 Days*.


def turn(t):
    """The pivot line after the struggle: short, bold, ink."""
    return p(f'<b style="color:{INK};">{t}</b>', 18)


E['02-technext-email-pdf-is-not-an-einvoice'] = card(
    '02-technext-email-pdf-is-not-an-einvoice',
    subject='Your invoices deserve to be paid, not sent back',
    pre='We hate seeing good work held up by a missing TIN. Let us take that off your hands. 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='Invoicing', h1=f'Every invoice right, {hl("the first time")}',
    body=lambda: hook('Another invoice comes back. Wrong TIN, a missing name, VAT not shown. Your customer&rsquo;s accountant will not book it, and your payment waits.')
    + turn('We set up your invoicing so that stops at the source.')
    + points([('Checked before it leaves.', 'Name, TIN and VAT in place on every invoice.'),
              ('Numbers that never clash.', 'Each branch runs its own series, automatically.'),
              ('Paid sooner.', 'Clean invoices go straight into your customer&rsquo;s books.')])
    + offer() + button(CTA, BOOK) + NOTE)

E['03-technext-email-cas-reports-from-one-setup'] = card(
    '03-technext-email-cas-reports-from-one-setup',
    subject='Imagine going home on time at month&#8209;end',
    pre='No more late nights making the numbers agree. This one is for your team. 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='Month&#8209;end', h1=f'Close the month {hl("without the late nights")}',
    body=lambda: hook('Last week of the month. Your team is re&#8209;keying sales, chasing supplier bills and staying late to make the reports agree.')
    + turn('We end that routine.')
    + points([('Reports in minutes.', 'Books, 2307, SLSP and SAWT straight from your records.'),
              ('Numbers that agree.', 'One set of records, nothing matched by hand.'),
              ('Your team home on time.', 'Month&#8209;end no longer rests on one tired person.')])
    + offer() + button(CTA, BOOK) + NOTE)

E['04-technext-email-keep-your-current-software'] = card(
    '04-technext-email-keep-your-current-software',
    subject='You never have to start over with us',
    pre='Keep the system you know. We will close the gaps around it. 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='No system swap', h1=f'Fix the gaps, {hl("keep your system")}',
    body=lambda: hook('Changing systems sounds like months of disruption, retraining and lost history. So the problems stay, and your team keeps working around them.')
    + turn('With us, you do not have to choose.')
    + points([('Nothing ripped out.', 'We connect to the software your team already knows.'),
              ('Not a day of history lost.', 'Years of records stay right where they are.'),
              ('Only the gaps closed.', 'Invoicing and reports set up properly.')])
    + offer() + button(CTA, BOOK) + NOTE)

E['05-technext-email-what-happens-after-you-book'] = card(
    '05-technext-email-what-happens-after-you-book',
    subject='Give us 15 minutes, we will give you clarity',
    pre='One short call with an expert adviser, and you will know exactly what to fix. 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='How it works', h1=f'15 minutes. {hl("A clear plan.")}',
    body=lambda: hook('You know something in your invoicing or books is not right. You just do not know what to fix first, or what it will take.')
    + turn('Give us 15 minutes and that changes.')
    + steps([('Listen', 'We hear how your team invoices and reports today.'),
             ('Advise', 'We tell you exactly what to fix, and why.'),
             ('Set up', 'Our experts do the work, as quick as 5 Days*.')])
    + GAP + button(CTA, BOOK) + note('Prefer a phone call? Reply with your mobile number and a good time.'))

E['06-technext-email-clean-six-records'] = card(
    '06-technext-email-clean-six-records',
    subject='The real reason set&#8209;ups drag on',
    pre='It is almost never the system. Here is what we clean up with you first. 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='For your finance team', h1=f'Clean data, {hl("a set&#8209;up that flies")}',
    body=lambda: hook('Most delays have nothing to do with the system. They come from customer details that do not match, gaps in invoice numbers and balances nobody trusts.')
    + turn('We clean these up with you, then move fast.')
    + points([('Customer names and TINs.', 'Matched to every customer&rsquo;s registration.'),
              ('Invoice series per branch.', 'One clean series each, no gaps.'),
              ('Opening balances.', 'Reconciled, so your first month starts right.')])
    + offer(f'Clean data in, and our <b style="color:{INK};">{OFFER}</b> runs as quick as 5 Days*.') + button(CTA, BOOK) + NOTE)

E['07-technext-email-einvoicing-provider-questions'] = card(
    '07-technext-email-einvoicing-provider-questions',
    subject='We will still pick up in December',
    pre='Anyone can sound good on a sales call. Here is how to know who stays. 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='Before you sign', h1=f'Ask any partner {hl("these three questions")}',
    body=lambda: hook('The sales call is easy. The real test comes later: an invoice error on a Friday, a report due tomorrow, and nobody picks up.')
    + steps([('Who fixes an invoice error?', 'You want a named team, not a ticket queue.'),
             ('What do you connect to?', 'Your current software should stay.'),
             ('Who answers in the last week of December?', 'Year&#8209;end is when support matters most.')])
    + GAP + offer(f'Our answer to all three: our own expert advisers in Taguig City pick up, before and after your <b style="color:{INK};">{OFFER}</b>.')
    + button(CTA, BOOK) + NOTE)

E['08-technext-email-owner-four-questions'] = card(
    '08-technext-email-owner-four-questions',
    subject='You deserve a back office that looks after you',
    pre='Stop chasing. Invoices right, reports on time, one team to call. 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='For business owners', h1=f'A back office {hl("you never chase")}',
    body=lambda: hook('Did the invoices go out right? Are the reports ready? You ask, and next month you ask again. Running a business should not mean chasing your own back office.')
    + turn('We take that off your desk.')
    + points([('Invoices right first time.', 'Fewer corrections, happier customers.'),
              ('Reports ready when you need them.', 'Printed from your records, not rebuilt.'),
              ('One team to call.', 'Our expert advisers set it up and stay with you.')])
    + offer() + button(CTA, BOOK) + NOTE)

E['09-technext-email-cas-or-cba'] = card(
    '09-technext-email-cas-or-cba',
    subject='Win back the hours lost to typing it twice',
    pre='Enter every sale once and watch it land everywhere it should. 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='One system', h1=f'Enter it once. {hl("Done everywhere.")}',
    body=lambda: hook('The same sale typed into one tool, then another, then checked again at month&#8209;end. Every extra step is a chance for a mistake, and an afternoon gone.')
    + turn('We connect it all into one system.')
    + points([('Enter once.', 'Every sale flows to your books and reports.'),
              ('Five years in one place.', 'Ready the moment your accountant or auditor asks.'),
              ('Registered the right way.', 'Matched to the system you actually run.')])
    + offer() + button(CTA, BOOK) + NOTE)

E['10-technext-email-how-we-work'] = card(
    '10-technext-email-how-we-work',
    subject='No pitch, just people who stay',
    pre='Expert advisers who listen first, deliver, and are still here at month&#8209;end. 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='How we work', h1=f'{hl("Expert advisers")} who solve, not sell',
    body=lambda: hook('You have sat through the pitch before: big promises, a long project, and a team that disappears after go&#8209;live.')
    + turn('We work the other way round.')
    + steps([('Listen', 'How your team works today.'), ('Advise', 'What fits, and why.'),
             ('Implement', 'As quick as 5 Days*, by our own advisers.'), ('Stay', 'Here for every month&#8209;end question.')])
    + GAP + B.stats() + GAP + button(CTA, BOOK) + NOTE)

E['11-technext-email-reply-1-2-3'] = letter(
    '11-technext-email-reply-1-2-3',
    subject='Just one number, and we will take it from here',
    pre='Reply 1, 2 or 3. That is all it takes. 5 Days* BIR CAS Set&#8209;Up.',
    body=lambda: p('You contacted TechNext a while ago. If invoicing, reports or month&#8209;end still eat your team&rsquo;s time, one reply gets it moving. Pick a number:', 18, 16, 26, INK)
    + B.numbered([('1', f'Yes, let&rsquo;s talk this week about the {OFFER}. We will send you two time slots.'),
                  ('2', 'Not yet. One useful note a month, nothing more.'),
                  ('3', 'Not for us. We will close your file.')])
    + p('Or pick a time yourself:', 14) + button(CTA, BOOK) + B.SP14)

E['12-technext-email-book-before-the-holidays'] = letter(
    '12-technext-email-book-before-the-holidays',
    subject='Before the holidays, let us take this off your plate',
    pre='Slots before Christmas go first. Book yours this week. 5 Days* BIR CAS Set&#8209;Up.',
    body=lambda: p('Short one. December is when everything piles up: year&#8209;end reports, holiday leave and very few working days left.', 14, 16, 26, INK)
    + p(f'If your set&#8209;up is still open, book this week. Slots before the holidays go first, and our {OFFER} can start right after a 15&#8209;minute call, as quick as 5 Days*.')
    + button(CTA, BOOK) + B.SP14
    + p('Already sorted? Reply &ldquo;sorted&rdquo; and we will stop the reminders.', 0))

E['13-technext-email-start-2027-clean-books'] = card(
    '13-technext-email-start-2027-clean-books',
    subject='Let 2027 be the year it finally gets easy',
    pre='Leave the corrections and late month&#8209;ends in 2026. We will help you start clean. 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='New year, new books', h1=f'Start 2027 {hl("without last year&rsquo;s headaches")}',
    body=lambda: hook('Remember the invoice corrections, the late month&#8209;ends and the reports that would not agree? January is your one clean break to leave all of it in 2026.')
    + turn('We set you up to start the year right.')
    + points([('Invoices in series from day one.', 'Per branch, from the first sale of the year.'),
              ('Reports from the same records.', 'No rebuild at month&#8209;end.'),
              ('Your current software connected.', 'Nothing replaced, nothing lost.')])
    + offer() + button(CTA, BOOK) + NOTE)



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
