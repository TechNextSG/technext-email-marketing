# TechNext all-leads drip, SHORT version (owner 14 Dec 2026):
#   "less text as much as possible ... not focus on BIR, but TechNext services and value we can give the client ...
#    more professional, engaging".
# Same emails 02-13 as dec09-all-leads (same slugs, banners, Odoo drafts #8-#19, segments and send dates); copy cut to
# ~60-110 words: greeting, two-sentence hook, three value points (or steps), one offer line, button, sign-off.
# Shell, type scale and helpers come from the 14 Dec unify pass in ../dec09-all-leads/build_dec09.py.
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
E['02-technext-email-pdf-is-not-an-einvoice'] = card(
    '02-technext-email-pdf-is-not-an-einvoice',
    subject='Invoices that go out right the first time',
    pre='No corrections and no chasing. How we set up invoicing that works from the first send. 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='Invoicing', h1=f'Invoices that go out {hl("right the first time")}',
    body=lambda: hook('Every invoice that comes back costs your team time and your customer patience. We set up your system so invoices are right before they leave.')
    + points([('Numbered and locked.', 'Each invoice takes the next number in its branch series.'),
              ('Customer details checked.', 'Name and TIN in place before it sends.'),
              ('VAT shown clearly.', 'On its own line, ready for your customer&rsquo;s accountant.')])
    + offer() + button(CTA, BOOK) + NOTE)

E['03-technext-email-cas-reports-from-one-setup'] = card(
    '03-technext-email-cas-reports-from-one-setup',
    subject='Month-end reports without the rebuild',
    pre='Books and reports printed from the records you already keep. 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='Reporting', h1=f'Month&#8209;end reports, {hl("without the rebuild")}',
    body=lambda: hook('If month&#8209;end means rebuilding reports in spreadsheets, your team is doing work your system should do. We set it up so reports print from the records you already keep.')
    + points([('Hours back every month.', 'No more copying numbers between files.'),
              ('The same numbers everywhere.', 'Books, 2307, SLSP and SAWT from one set of records.'),
              ('No single point of failure.', 'Month&#8209;end no longer waits for one person.')])
    + offer() + button(CTA, BOOK) + NOTE)

E['04-technext-email-keep-your-current-software'] = card(
    '04-technext-email-keep-your-current-software',
    subject='Keep the software your team already knows',
    pre='No system swap and no retraining. We connect to the tools you use today. 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='No system swap', h1=f'Keep the software {hl("your team knows")}',
    body=lambda: hook('Replacing a whole system is the project every team dreads. You do not need to. We connect to what you use today and add only what is missing.')
    + points([('Your history stays.', 'No migration of years of records.'),
              ('Your team keeps its pace.', 'No retraining in your busiest month.'),
              ('Only the gaps change.', 'Invoicing and reports, set up properly.')])
    + offer() + button(CTA, BOOK) + NOTE)

E['05-technext-email-what-happens-after-you-book'] = card(
    '05-technext-email-what-happens-after-you-book',
    subject='15 minutes to a clear plan',
    pre='No slides and no hard sell. A short call with an expert adviser, and you leave with a plan. 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='How it works', h1=f'15 minutes to {hl("a clear plan")}',
    body=lambda: hook('Most vendor calls mean an hour of slides. Ours is 15 minutes with an expert adviser, and you leave knowing exactly what comes next.')
    + steps([('Listen', 'How you invoice and report today.'),
             ('Advise', 'What fits your business, and why.'),
             ('Set up', 'As quick as 5 Days*, connected to your current software.')])
    + GAP + button(CTA, BOOK) + note('Prefer a phone call? Reply with your mobile number and a good time.'))

E['06-technext-email-clean-six-records'] = card(
    '06-technext-email-clean-six-records',
    subject='Clean data makes every set-up faster',
    pre='Three records your team can tidy this week, with or without us. 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='For your finance team', h1=f'Clean data, {hl("faster set&#8209;up")}',
    body=lambda: hook('The fastest set&#8209;ups we run all start the same way: with clean data. Three records make the biggest difference.')
    + points([('Customer names and TINs.', 'Matched to each customer&rsquo;s registration.'),
              ('Invoice series per branch.', 'One series each, with no gaps.'),
              ('Opening balances.', 'Reconciled to your last closed month.')])
    + offer(f'With these in order, our <b style="color:{INK};">{OFFER}</b> can run as quick as 5 Days*.') + button(CTA, BOOK) + NOTE)

E['07-technext-email-einvoicing-provider-questions'] = card(
    '07-technext-email-einvoicing-provider-questions',
    subject='Three questions to ask any system partner',
    pre='Before you sign with anyone, ask these three. 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='Before you sign', h1=f'Three questions for {hl("any system partner")}',
    body=lambda: hook('A good partner proves its value after the sale, at month&#8209;end and year&#8209;end. These three questions show you who will still be there.')
    + steps([('Who fixes an invoice error?', 'You want a named team, not a ticket queue.'),
             ('What do you connect to?', 'Your current software should stay.'),
             ('Who answers in the last week of December?', 'Year&#8209;end is when support matters most.')])
    + GAP + offer(f'Our answer to all three: our own expert advisers in Taguig City, before and after your <b style="color:{INK};">{OFFER}</b>, as quick as 5 Days*.')
    + button(CTA, BOOK) + NOTE)

E['08-technext-email-owner-four-questions'] = card(
    '08-technext-email-owner-four-questions',
    subject='A back office you do not have to chase',
    pre='Invoices right first time, reports on time, one team to call. 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='For business owners', h1=f'A back office you {hl("do not have to chase")}',
    body=lambda: hook('As an owner, you should not need to know every tax rule. You need invoices that go out right, reports on time and one team to call.')
    + points([('Invoices right first time.', 'Fewer corrections for your customers.'),
              ('Reports on time.', 'Printed from your records, not rebuilt.'),
              ('One team to call.', 'Our expert advisers set it up and stay with you.')])
    + offer() + button(CTA, BOOK) + NOTE)

E['09-technext-email-cas-or-cba'] = card(
    '09-technext-email-cas-or-cba',
    subject='One system for your invoices and books',
    pre='Invoices, books and reports in one place, connected to what you already use. 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='One system', h1=f'One system for your {hl("invoices and books")}',
    body=lambda: hook('When invoices live in one tool and books in another, someone copies numbers between them every week. One connected system ends that.')
    + points([('Enter once.', 'Each sale flows to your books and reports.'),
              ('Five years in one place.', 'Ready when your accountant or auditor asks.'),
              ('Registered the right way.', 'We match your registration to the system you run.')])
    + offer() + button(CTA, BOOK) + NOTE)

E['10-technext-email-how-we-work'] = card(
    '10-technext-email-how-we-work',
    subject='Expert advisers who listen first',
    pre='Who you will work with, and how. 142 projects delivered. 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='How we work', h1=f'{hl("Expert advisers")} who listen first',
    body=lambda: hook('Many teams who call us have been sold to before. We work the other way round: we listen, recommend what fits, then set it up with you.')
    + steps([('Listen', 'How your team works today.'), ('Advise', 'What fits, and why.'),
             ('Implement', 'As quick as 5 Days*, with our own advisers.'), ('Stay', 'Here for the month&#8209;end questions.')])
    + GAP + B.stats() + GAP + button(CTA, BOOK) + NOTE)

E['11-technext-email-reply-1-2-3'] = letter(
    '11-technext-email-reply-1-2-3',
    subject='Reply with 1, 2 or 3',
    pre='One number tells us what you need next. 5 Days* BIR CAS Set&#8209;Up.',
    body=lambda: p('You contacted TechNext a while ago. Rather than guess what you need, we will let you choose. Reply with one number:', 18, 16, 26, INK)
    + B.numbered([('1', f'Yes, let&rsquo;s talk this week about the {OFFER}. We will send you two time slots.'),
                  ('2', 'Not yet. One useful note a month, nothing more.'),
                  ('3', 'Not for us. We will close your file.')])
    + p('Or pick a time yourself:', 14) + button(CTA, BOOK) + B.SP14)

E['12-technext-email-book-before-the-holidays'] = letter(
    '12-technext-email-book-before-the-holidays',
    subject='Book now before the holidays close your December',
    pre='Christmas and New Year take a big bite out of December. 5 Days* BIR CAS Set&#8209;Up.',
    body=lambda: p('Short one. Between Christmas and the New Year, December has very few working days left.', 14, 16, 26, INK)
    + p(f'If your set&#8209;up is still open, book this week: slots before the holidays go first. Our {OFFER} can start right after a 15&#8209;minute call, as quick as 5 Days*.')
    + button(CTA, BOOK) + B.SP14
    + p('Already sorted? Reply &ldquo;sorted&rdquo; and we will stop the reminders.', 0))

E['13-technext-email-start-2027-clean-books'] = card(
    '13-technext-email-start-2027-clean-books',
    subject='Start 2027 with one clean system',
    pre='January is the cleanest moment to start fresh. 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='New year, new books', h1=f'Start 2027 with {hl("one clean system")}',
    body=lambda: hook('January is the one month your books start fresh. It is the best moment to bring invoices, books and reports into one system.')
    + points([('Invoices in series, per branch.', 'From the first day of the year.'),
              ('Reports from the same records.', 'No rebuild at month&#8209;end.'),
              ('Your current software connected.', 'Nothing replaced.')])
    + offer() + button(CTA, BOOK) + NOTE)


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
        h, t = B.build(slug, d), B.text(d)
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
