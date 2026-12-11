# TechNext WELCOME series for NEW leads (11 Dec 2026, gap 1 on the email + messaging flowchart).
# Who: every lead that lands in technext.odoo.com CRM AFTER 10 Dec (web form, email reply, referral) and is not in the All-Leads drip.
# Three emails in 7 days: W1 on arrival (Jeric letter), W2 three days later (coverage check), W3 seven days after arrival (six records + last nudge).
# Evergreen: no deadline date anywhere, so the set keeps working after 31 Dec 2026.
# Reuses the All-Leads shell, tokens, value box, "why us" reasons, CTA and audit rules (imports build_dec09).
# Usage: python build_dec11.py -> emails/dec11-welcome/NN-*.html (Odoo-ready), preview/, text/dec11-welcome/, index.html
import html, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'dec09-all-leads'))
import build_dec09 as A  # noqa: E402
D, K = A.D, A.K
ROOT = HERE.parent.parent
OUT_P, OUT_T = HERE / 'preview', ROOT / 'text/dec11-welcome'
INK, MUTED, OFFER, CTA, BOOK = A.INK, A.MUTED, A.OFFER, A.CTA, A.BOOK
p, h2, hl, button, steps, hi, note, sign = A.p, A.h2, A.hl, A.button, A.steps, A.hi, A.note, A.sign
GAP, SP14, value, why_us, offer_line, hook, numbered = A.GAP, A.SP14, A.value, A.why_us, A.offer_line, A.hook, A.numbered

D.WHY_YOU = ('You are receiving this because you contacted TechNext through our website, booking page, ads, email or a referral. '
             'Not relevant any more? Unsubscribe below and we will stop.')

A.WHY['keep2'] = ('Your software stays.', 'We connect to the POS or accounting software you use today, so your team keeps working the way it already does.')

STOP = 'Stops when the lead books a call, replies, unsubscribes, or Jeric moves it to Discovery or later.'
E = {}

# ---------------------------------------------------------------- W1 on arrival (letter from Jeric)
E['01-technext-welcome-what-happens-next'] = dict(
    seg='Every new lead', send='On arrival (same working day)', layout='letter', strip=False,
    angle='Welcome: a person, a small next step', video='Intro film v2 (1 min) as a thumbnail link, optional',
    subject='Thanks for contacting us, here is what happens next',
    pre='A 15&#8209;minute talk, three things to have ready, and the plan you leave with. 5 Days* BIR CAS Set&#8209;Up.',
    body=lambda: hi()
    + p('Thank you for getting in touch with TechNext. I am Jeric, and I look after your enquiry from here. '
        'I will call you within one working day. If we miss each other, this email has everything you need to take the next step yourself.', 18, 16, 26, INK)
    + p('The next step is a <b style="color:#1F1F3D;">15&#8209;minute talk</b> with me and our BIR Compliance Expert, online and at no charge:', 14, 16, 26)
    + numbered([('1', 'We ask how you invoice and keep your books today.'),
                ('2', 'You get a plain answer: what your set&#8209;up needs, what we need from you, and what stays with your accountant.'),
                ('3', f'If it fits, our <b style="color:#1F1F3D;">{OFFER}</b> starts right after, as quick as 5 Days* once your data is ready. Your current software stays.')])
    + button(CTA, BOOK) + SP14
    + value('Have these three ready and the 15 minutes go twice as far', [
        ('One recent invoice.', 'Any one. It shows us how your invoices are issued today.'),
        ('Your branches and their invoice series.', 'Each branch issues its own series, so this sets the size of the job.'),
        ('The names of the software you use.', 'POS, accounting, payroll. We tell you on the call what connects.')], kicker='Before the call')
    + GAP + p('Prefer a phone call at a set time? Reply with your mobile number and a good time, and I will call you then.')
    + sign(D.SIGN_JERIC),
)

# ---------------------------------------------------------------- W2 three days after arrival (coverage check)
E['02-technext-welcome-three-questions'] = dict(
    seg='New leads not booked yet', send='3 days after arrival, 06:00', layout='card', strip=False,
    angle='Clarity: where do we stand with BIR?', video='60 sec "Am I covered?" explainer, optional',
    subject='Three BIR e-invoicing questions for your business',
    pre='Three yes&#8209;or&#8209;no questions, five minutes with your accountant, and you know your next step. Then see how our 5 Days* BIR CAS Set&#8209;Up fits.',
    eyebrow='BIR e&#8209;invoicing check',
    h1=f'Three {hl("BIR&nbsp;e&#8209;invoicing")} questions for your business',
    body=lambda: hi()
    + hook('Most businesses that contact us start with the same question: does the BIR e&#8209;invoicing rule cover us? Here is how to answer it in five minutes.')
    + p(f'Under {A.LAW}, three questions settle it:', 22, 16, 26)
    + steps([('Do you use a CAS or a CBA?', 'Businesses with a registered computerised accounting system (CAS) or computerised books of accounts (CBA) are covered.'),
             ('Are you a large taxpayer?', 'Taxpayers under the Large Taxpayers Service are covered.'),
             ('Do you sell online?', 'E&#8209;commerce sellers are covered. Micro taxpayers are exempt.')])
    + GAP + p('A yes to any of them means the question is no longer if, but how. The how takes preparation: clean data, the right registration, and invoices that come out of your system numbered and locked.', 10, 15, 24, INK)
    + GAP + value('Covered or not, this already applies to you', [
        ('The invoice proves the sale.', 'Since the Ease of Paying Taxes (EOPT) Act, the invoice is the document for goods and services alike. The official receipt no longer does that job.'),
        ('Your customers need your invoice to claim VAT.', 'A VAT&#8209;registered customer claims input VAT from your invoice, so it has to show their name and TIN.'),
        ('Your books are kept for five years.', 'Records spread across files and laptops are the ones that go missing when someone asks for them.')], kicker='Under the EOPT Act')
    + why_us('reg', 'fields', 'keep2') + offer_line() + button(CTA, BOOK)
    + note('In 15 minutes you will know what your set&#8209;up needs and how soon it can start. Online, at no charge. Your accountant or RDO confirms coverage; we never decide that for you.')
    + sign(D.SIGN_TEAM),
)

# ---------------------------------------------------------------- W3 seven days after arrival (six records + last nudge)
E['03-technext-welcome-six-records'] = dict(
    seg='New leads not booked yet', send='7 days after arrival, 06:00', layout='card', strip=False,
    angle='Useful work today, then the last nudge', video=None,
    subject='Six records your team can clean this week',
    pre='The fastest set&#8209;ups start with clean data. Six records to sort this week, with or without us. 5 Days* BIR CAS Set&#8209;Up.',
    eyebrow='For your finance team',
    h1=f'Six records your team can {hl("clean this week")}',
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
    + GAP + p(f'Clean data is what makes &ldquo;as quick as 5 Days*&rdquo; possible, and it is the first thing we check together in our <b style="color:{INK};">{OFFER}</b>.', 0, 15, 24)
    + why_us('reports', 'people', 'records')
    + button(CTA, BOOK)
    + note('This is the last email in this short welcome series. Prefer a call? Reply with your mobile number and a good time.')
    + sign(D.SIGN_TEAM),
)


def hub(items):
    rows = ''.join(f'<tr><td>{html.escape(K.plain(d["send"]))}</td><td><a href="#{s}">W{s[1]}</a></td><td>{html.escape(K.plain(d["subject"]))}</td>'
                   f'<td>{html.escape(K.plain(d["seg"]))}</td><td>{html.escape(d["angle"])}</td></tr>' for s, d in items)
    cards = ''.join(f'''<section class="card" id="{s}"><div class="meta"><span class="seg">{d["seg"]}</span><span class="when">{d["send"]}</span><span class="ang">{html.escape(d["angle"])}</span></div>
<h2>W{s[1]} &middot; {html.escape(K.plain(d["subject"]))}</h2><p class="pre"><b>Preheader:</b> {html.escape(K.plain(d["pre"]))}</p>
{f'<p class="vid">Video slot (optional): {html.escape(d["video"])}</p>' if d["video"] else ''}
<div class="frames"><iframe src="preview/{s}.html" title="{s} desktop" class="d" loading="lazy"></iframe><iframe src="preview/{s}.html" title="{s} mobile" class="m" loading="lazy"></iframe></div>
<p class="files"><a href="{s}.html">Odoo HTML</a> &middot; <a href="../../text/dec11-welcome/{s}.txt">Plain text</a></p></section>''' for s, d in items)
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>Welcome emails for new leads, Dec 2026</title>
<style>:root{{--ink:#1F1F3D;--body:#4C4C63;--muted:#8888A0;--line:#E7E4E9;--blue:#3167CA;--bg:#F3F5FA}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 Inter,Arial,sans-serif}}
header,main{{max-width:1180px;margin:0 auto;padding:24px 16px 8px}}h1{{font:800 28px/1.2 'Plus Jakarta Sans',Arial,sans-serif;margin:0 0 8px}}
header p{{color:var(--body);margin:0 0 8px;max-width:880px}}
.tbl{{width:100%;border-collapse:collapse;background:#fff;border:1px solid var(--line);border-radius:12px;overflow:hidden;font-size:13px;margin:14px 0}}
.tbl th,.tbl td{{text-align:left;padding:9px 10px;border-bottom:1px solid var(--line);vertical-align:top}}.tbl th{{background:#EAF0FB;color:#1E4691}}
.card{{background:#fff;border:1px solid var(--line);border-radius:16px;padding:22px;margin:18px 0}}
.meta{{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:8px}}.meta span{{font-size:12px;font-weight:600;border-radius:999px;padding:3px 10px}}
.seg{{background:#EAF0FB;color:#1E4691}}.when{{background:#FDF6E9;color:#A96B00}}.ang{{background:#EAF7EF;color:#1D7A46}}
.card h2{{font:800 20px/1.3 'Plus Jakarta Sans',Arial,sans-serif;margin:0 0 4px}}.pre{{color:var(--body);font-size:13px;margin:0 0 8px}}
.vid{{font-size:13px;color:#A96B00;margin:0 0 12px}}.frames{{display:flex;gap:16px;align-items:flex-start}}
iframe{{border:1px solid var(--line);border-radius:12px;background:#F3F5FA}}.d{{width:700px;height:900px;flex:none}}.m{{width:375px;height:900px;flex:none}}
.files a{{color:var(--blue);font-weight:600}}.status{{background:#FDF6E9;color:#7A4E00;border-radius:10px;padding:10px 14px}}
@media (max-width:1140px){{.d{{display:none}}.m{{width:100%;max-width:375px}}.tbl{{display:block;overflow-x:auto}}}}</style></head><body>
<header><h1>Welcome emails for new leads &middot; 3 emails in 7 days</h1>
<p class="status"><b>Status 11 Dec: drafts only.</b> Not loaded into Odoo, nothing scheduled. Built for gap 1 on the <a href="https://technextsg.github.io/technext-marketing-dashboard/email-flowchart.html">email + messaging flowchart</a>.</p>
<p><b>Who gets it:</b> every lead that lands in the Odoo CRM after 10 Dec (web form, email reply, referral) and is not in the All&#8209;Leads drip. Anyone who books on the Odoo page skips this series: they get the Odoo confirmation and reminders instead.</p>
<p><b>Stop rule:</b> {STOP}</p>
<p><b>How it would be sent (to decide):</b> our Odoo has no Marketing Automation app, so the options are (1) W1 as an Odoo email template Jeric sends from the lead, W2 + W3 as a Monday + Thursday 06:00 mailing to the new leads that are due, or (2) add Marketing Automation to Odoo and let it send all three on the timer. Nothing is loaded until the owner says which.</p>
<p><b>Evergreen:</b> no deadline date in any email, so the set keeps working after 31 Dec. Offer: {OFFER}. One button each: {CTA} &rarr; technext.odoo.com/appointment/2.</p></header>
<main><table class="tbl"><tr><th>When</th><th>#</th><th>Subject</th><th>Who</th><th>Hook</th></tr>{rows}</table>
{cards}</main></body></html>
'''


if __name__ == '__main__':
    for d_ in (OUT_P, OUT_T):
        d_.mkdir(parents=True, exist_ok=True)
    bad = 0
    for slug, d in E.items():
        h, t = A.build(slug, d), A.text(d)
        t = re.sub(r'(?m)^(\d)(?=[A-Z])', r'\1. ', t).replace('\u2713', '\u2713 ')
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
        if re.search(r'31\s*(&nbsp;)?Dec|deadline|December|January|(?<!-)\b202[67]\b', K.plain(re.sub(r'(?s)<style.*?</style>', '', h)) + ' ' + K.plain(d['pre']), re.I): bad += 1; print(f'  DATE/DEADLINE IN EVERGREEN {slug}')
        btn = h.count(f'<a href="{BOOK}"'); short = h.count('/book/')
        if btn != 1 or short: bad += 1; print(f'  CTA {slug}: {btn} booking links, {short} /book/ links')
        print(f'{slug}: {len(h.encode()) // 1024} KB, 5 Days* x{n5}, words {len(vis.split())}, subj {len(K.plain(d["subject"]))}c | {K.plain(d["subject"])}')
    (HERE / 'index.html').write_text(hub(list(E.items())), encoding='utf-8', newline='\n')
    print('issues:', bad)
