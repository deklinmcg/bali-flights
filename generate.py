#!/usr/bin/env python3
"""Generate index.html for the Bali flights comparison page."""
import html

AIRPORTS = {
    'LHR': 'London Heathrow', 'LGW': 'London Gatwick', 'STN': 'London Stansted',
    'HAK': 'Haikou (Hainan, China)', 'KUL': 'Kuala Lumpur', 'SIN': 'Singapore',
    'PVG': 'Shanghai Pudong', 'PKX': 'Beijing Daxing', 'CAN': 'Guangzhou',
    'BKK': 'Bangkok', 'DEL': 'Delhi', 'DPS': 'Bali (Denpasar)',
    'DXB': 'Dubai', 'DOH': 'Doha',
    'SHA': 'Shanghai Hongqiao', 'PEK': 'Beijing Capital', 'HAN': 'Hanoi',
}

def d(s):  # '2026-08-05 22:00' -> 'Wed 5 Aug, 22:00'
    from datetime import datetime
    dt = datetime.strptime(s, '%Y-%m-%d %H:%M')
    return dt.strftime('%a %-d %b, %H:%M')

CN = [
  dict(price='£1,291', badge=('2 days in Shanghai','best'), date='Wed 5 Aug', title='Hainan Airlines to Shanghai (2 full days), then Batik Air via KL to Bali',
    note='Split ticket: London→Shanghai (£897) and Shanghai→Bali (£394). You land at Hongqiao (SHA) but fly out from Pudong (PVG) — allow for the cross-town transfer. The onward flight leaves at 02:20, so you head to the airport late on the evening of the 8th.',
    ev=[('seg','Hainan Airlines','LHR','2026-08-05 22:00','HAK','2026-08-06 16:30'),
        ('stop','3h connection in Haikou (same ticket)','layover'),
        ('seg','Hainan Airlines','HAK','2026-08-06 19:50','SHA','2026-08-06 23:05'),
        ('stop','Two full days in Shanghai (51h). Separate ticket from here — and you switch airports to Pudong.','split'),
        ('seg','Batik Air','PVG','2026-08-09 02:20','KUL','2026-08-09 08:00'),
        ('stop','8.5h in Kuala Lumpur','layover'),
        ('seg','Batik Air','KUL','2026-08-09 16:30','DPS','2026-08-09 19:40')]),
  dict(price='£1,359', badge=('A day in Beijing','simple'), date='Wed 5 Aug', title='China Eastern to Beijing (a full day), then Vietjet via Hanoi to Bali',
    note='Split ticket: London→Beijing (£833) and Beijing→Bali (£526). You arrive at Beijing Capital (PEK) and depart from Daxing (PKX) — they are on opposite sides of the city, so plan the transfer. The Vietjet leaves at 01:20, so it is really the late night of the 7th.',
    ev=[('seg','China Eastern','LGW','2026-08-05 22:00','PVG','2026-08-06 16:30'),
        ('stop','5h connection in Shanghai (same ticket)','layover'),
        ('seg','China Eastern','PVG','2026-08-06 21:35','PEK','2026-08-06 23:50'),
        ('stop','A full day in Beijing (25h). Separate ticket from here — and you switch airports to Daxing.','split'),
        ('seg','Vietjet','PKX','2026-08-08 01:20','HAN','2026-08-08 03:55'),
        ('stop','6.5h in Hanoi','layover'),
        ('seg','Vietjet','HAN','2026-08-08 10:25','DPS','2026-08-08 16:25')]),
]

# Each option: price, date label, title, badge, note, and a list of events.
# Event: ('seg', airline, dep_code, dep_time, arr_code, arr_time) or ('stop', text, kind)
# kind: 'stop' (planned stopover, same ticket) | 'split' (separate ticket boundary) | 'layover'
AVOID = [
  dict(price='£1,007', badge=('Best value','best'), date='Wed 5 Aug', title='Hainan Airlines via Haikou + Kuala Lumpur, Batik Air to Bali',
    note='Split ticket: London→KL (£788) and KL→Bali (£219) booked separately.',
    ev=[('seg','Hainan Airlines','LHR','2026-08-05 22:00','HAK','2026-08-06 16:30'),
        ('stop','24h stopover in Haikou — a night and a day on Hainan island','layover'),
        ('seg','Hainan Airlines','HAK','2026-08-07 16:20','KUL','2026-08-07 19:55'),
        ('stop','Overnight + day in Kuala Lumpur (22h). Separate ticket from here — collect bags, re-check in.','split'),
        ('seg','Batik Air','KUL','2026-08-08 17:50','DPS','2026-08-08 21:00')]),
  dict(price='£1,060', badge=None, date='Wed 5 Aug', title='Hainan Airlines via Haikou + Singapore, Scoot direct to Bali',
    note='Split ticket: London→Singapore (£800) and Singapore→Bali (£260).',
    ev=[('seg','Hainan Airlines','LHR','2026-08-05 22:00','HAK','2026-08-06 16:30'),
        ('stop','31h stopover in Haikou','layover'),
        ('seg','Hainan Airlines','HAK','2026-08-07 23:50','SIN','2026-08-08 03:10'),
        ('stop','Nearly two days in Singapore (42h). Separate ticket from here.','split'),
        ('seg','Scoot','SIN','2026-08-09 21:15','DPS','2026-08-10 00:05')]),
  dict(price='£1,064', badge=None, date='Thu 6 Aug', title='China Eastern via Shanghai + Bangkok, Scoot to Bali (via Singapore)',
    note='Split ticket: London→Bangkok (£811) and Bangkok→Bali (£253). The Bali leg adds a night in Singapore too.',
    ev=[('seg','China Eastern','LHR','2026-08-06 21:20','PVG','2026-08-07 15:40'),
        ('stop','5.5h connection in Shanghai (same ticket)','layover'),
        ('seg','China Eastern','PVG','2026-08-07 21:15','BKK','2026-08-08 00:40'),
        ('stop','Two days in Bangkok (44h). Separate ticket from here.','split'),
        ('seg','Scoot','BKK','2026-08-09 20:35','SIN','2026-08-10 00:15'),
        ('stop','21h in Singapore','layover'),
        ('seg','Scoot','SIN','2026-08-10 21:15','DPS','2026-08-11 00:05')]),
  dict(price='£1,068', badge=('Fastest of the cheap','simple'), date='Fri 7 Aug', title='China Eastern via Shanghai + Singapore, same-evening Scoot direct to Bali',
    note='Split ticket: London→Singapore (£808) and Singapore→Bali (£260). Only 4h in Singapore between the two bookings — the riskiest self-transfer here.',
    ev=[('seg','China Eastern','LHR','2026-08-07 21:20','PVG','2026-08-08 15:40'),
        ('stop','20h stopover in Shanghai — an evening and morning in the city','layover'),
        ('seg','China Eastern','PVG','2026-08-09 11:30','SIN','2026-08-09 17:00'),
        ('stop','4h in Singapore. Separate ticket from here — tight but Changi is quick.','split'),
        ('seg','Scoot','SIN','2026-08-09 21:15','DPS','2026-08-10 00:05')]),
  dict(price='£1,136', badge=None, date='Fri 7 Aug', title='China Southern via Guangzhou + Kuala Lumpur, Batik Air to Bali',
    note='Split ticket: London→KL (£903) and KL→Bali (£233).',
    ev=[('seg','China Southern','LHR','2026-08-07 22:10','CAN','2026-08-08 16:55'),
        ('stop','3h connection in Guangzhou (same ticket)','layover'),
        ('seg','China Southern','CAN','2026-08-08 20:05','KUL','2026-08-09 00:15'),
        ('stop','Overnight in Kuala Lumpur (16h). Separate ticket from here.','split'),
        ('seg','Batik Air','KUL','2026-08-09 16:30','DPS','2026-08-09 19:40')]),
  dict(price='£1,385', badge=('Simplest booking','simple'), date='Thu 6 Aug', title='China Eastern — one single ticket via Shanghai + Beijing',
    note='One booking, one PNR, bags checked through to Bali, airline protection on every connection.',
    ev=[('seg','China Eastern','LGW','2026-08-06 21:55','PVG','2026-08-07 16:30'),
        ('stop','1.5h connection in Shanghai','layover'),
        ('seg','China Eastern','PVG','2026-08-07 18:00','PKX','2026-08-07 20:15'),
        ('stop','19h stopover in Beijing — the leave-the-airport-and-explore kind','layover'),
        ('seg','China Eastern','PKX','2026-08-08 15:30','DPS','2026-08-08 23:30')]),
]

AVOID_JULY = [
  dict(price='£1,535', badge=None, date='Thu 30 Jul', title='Split: Air India via Delhi to Singapore, KLM direct to Bali',
    note='Split ticket: London→Singapore (£1,268) and Singapore→Bali (£267).',
    ev=[('seg','Air India','LHR','2026-07-30 21:05','DEL','2026-07-31 12:05'),
        ('stop','1h connection in Delhi (same ticket)','layover'),
        ('seg','Air India','DEL','2026-07-31 13:10','SIN','2026-07-31 21:45'),
        ('stop','19h in Singapore. Separate ticket from here.','split'),
        ('seg','KLM','SIN','2026-08-01 17:00','DPS','2026-08-01 19:35')]),
  dict(price='£1,538', badge=None, date='Wed 29 Jul', title='China Southern — single ticket via Guangzhou (ex-Gatwick)',
    note='One booking, bags checked through.',
    ev=[('seg','China Southern','LGW','2026-07-29 17:10','CAN','2026-07-30 12:00'),
        ('stop','6.5h connection in Guangzhou','layover'),
        ('seg','China Southern','CAN','2026-07-30 18:30','DPS','2026-07-30 23:40')]),
  dict(price='£1,595', badge=('Fastest late-July','simple'), date='Wed 29 Jul', title='China Southern — single ticket via Guangzhou (ex-Heathrow), 18.5h door to door',
    note='One booking, bags checked through.',
    ev=[('seg','China Southern','LHR','2026-07-29 22:10','CAN','2026-07-30 17:00'),
        ('stop','1.5h connection in Guangzhou','layover'),
        ('seg','China Southern','CAN','2026-07-30 18:30','DPS','2026-07-30 23:40')]),
]

ME = [
  dict(price='£1,420', badge=('Cheapest via ME','best'), date='Wed 5 Aug', title='Emirates via Dubai + Kuala Lumpur, Batik Air to Bali — single ticket',
    note='Cheapest Middle East routing found, but slow: 14h overnight in Dubai plus a morning in KL.',
    ev=[('seg','Emirates','STN','2026-08-05 21:05','DXB','2026-08-06 07:05'),
        ('stop','14h layover in Dubai','layover'),
        ('seg','Emirates','DXB','2026-08-06 21:15','KUL','2026-08-07 08:35'),
        ('stop','8h layover in Kuala Lumpur','layover'),
        ('seg','Batik Air','KUL','2026-08-07 16:30','DPS','2026-08-07 19:40')]),
  dict(price='£1,420', badge=None, date='Thu 6 Aug', title='Emirates via Dubai + Kuala Lumpur — same routing, next day',
    note='Identical pattern to the 5 Aug option: 14h in Dubai, then via KL.',
    ev=[('seg','Emirates','STN','2026-08-06 21:05','DXB','2026-08-07 07:05'),
        ('stop','14h layover in Dubai','layover'),
        ('seg','Emirates','DXB','2026-08-07 21:15','KUL','2026-08-08 08:35'),
        ('stop','5.5h layover in Kuala Lumpur','layover'),
        ('seg','Batik Air','KUL','2026-08-08 14:00','DPS','2026-08-08 17:00')]),
  dict(price='£1,442', badge=None, date='Fri 7 Aug', title='Emirates via Dubai + Kuala Lumpur — quicker version (23h total)',
    note='Short connections all the way; no time to leave any airport.',
    ev=[('seg','Emirates','LGW','2026-08-07 14:35','DXB','2026-08-08 00:45'),
        ('stop','2.5h connection in Dubai','layover'),
        ('seg','Emirates','DXB','2026-08-08 03:10','KUL','2026-08-08 14:25'),
        ('stop','3.5h connection in Kuala Lumpur','layover'),
        ('seg','Batik Air','KUL','2026-08-08 17:50','DPS','2026-08-08 21:00')]),
  dict(price='£1,575', badge=('Fastest via ME','simple'), date='Wed 5 Aug', title='Emirates via Dubai — one stop, 19h door to door',
    note='The classic fast routing. Also available 6 Aug at the same price.',
    ev=[('seg','Emirates','LGW','2026-08-05 14:35','DXB','2026-08-06 00:45'),
        ('stop','2.5h connection in Dubai','layover'),
        ('seg','Emirates','DXB','2026-08-06 03:10','DPS','2026-08-06 16:35')]),
  dict(price='£1,510', badge=None, date='Wed 29 Jul', title='Emirates via Dubai + Kuala Lumpur — cheapest late-July via ME',
    note='13h overnight in Dubai, morning-to-afternoon in KL.',
    ev=[('seg','Emirates','STN','2026-07-29 21:05','DXB','2026-07-30 07:55'),
        ('stop','13h layover in Dubai','layover'),
        ('seg','Emirates','DXB','2026-07-30 21:15','KUL','2026-07-31 08:35'),
        ('stop','8h layover in Kuala Lumpur','layover'),
        ('seg','Batik Air','KUL','2026-07-31 16:30','DPS','2026-07-31 19:40')]),
  dict(price='£1,757', badge=None, date='Wed 29 Jul', title='Emirates via Dubai — fastest late-July via ME (19h)',
    note='One stop, short connection.',
    ev=[('seg','Emirates','STN','2026-07-29 14:35','DXB','2026-07-30 01:20'),
        ('stop','2h connection in Dubai','layover'),
        ('seg','Emirates','DXB','2026-07-30 03:10','DPS','2026-07-30 16:35')]),
  dict(price='£2,189', badge=('The voucher airline','warn'), date='Wed 29 or Thu 30 Jul', title='Qatar Airways via Doha — one stop, 17.8h',
    note='Cheapest Qatar fare found on any of your dates. Rises to £2,613–£2,635 for the August week. Even with the full £1,100 voucher applied this nets to £1,089 (July) or £1,513+ (August) — and it connects in Doha, which is ruled out anyway.',
    ev=[('seg','Qatar Airways','LHR','2026-07-29 21:55','DOH','2026-07-30 06:40'),
        ('stop','1.2h connection in Doha','layover'),
        ('seg','Qatar Airways','DOH','2026-07-30 07:50','DPS','2026-07-30 22:40')]),
]

COMPARE = [
  # date, best avoiding ME, best via ME, Qatar, verdict
  ('Wed 29 Jul', '£1,538 China Southern via Guangzhou (18.5–23.5h)', '£1,510 Emirates via Dubai + KL (40h) or £1,757 fast (19h)', '£2,189 (£1,089 after voucher)', 'Effectively a tie on price — Emirates is £28 cheaper but takes 40 hours; the fast Emirates costs £219 more.'),
  ('Thu 30 Jul', '£1,535 split via Delhi + Singapore', '£1,632 Emirates via Dubai (47h) or £1,939 fast', '£2,189 (£1,089 after voucher)', 'Avoiding the ME wins by £97–£404.'),
  ('Wed 5 Aug', '£1,007 split via Haikou + KL', '£1,420 Emirates via Dubai + KL (40h) or £1,575 fast', '£2,613 (£1,513 after voucher)', 'Avoiding the ME wins by £413–£568.'),
  ('Thu 6 Aug', '£1,064 split via Shanghai + Bangkok', '£1,420 Emirates via Dubai + KL or £1,575 fast', '£2,613 (£1,513 after voucher)', 'Avoiding the ME wins by £356–£511.'),
  ('Fri 7 Aug', '£1,068 split via Shanghai + Singapore', '£1,442 Emirates via Dubai + KL (23h)', '£2,635 (£1,535 after voucher)', 'Avoiding the ME wins by £374.'),
]

def esc(s): return html.escape(s, quote=False)

def card(o):
    b = ''
    if o['badge']:
        b = f'<span class="badge {o["badge"][1]}">{esc(o["badge"][0])}</span>'
    rows = []
    for e in o['ev']:
        if e[0] == 'seg':
            _, airline, dc, dt, ac, at = e
            rows.append(f'''<div class="seg">
        <div class="segrow"><span class="lbl dep">Take off</span><span class="city">{esc(AIRPORTS[dc])} <span class="code">{dc}</span></span><span class="time">{d(dt)}</span></div>
        <div class="segrow"><span class="lbl arr">Land</span><span class="city">{esc(AIRPORTS[ac])} <span class="code">{ac}</span></span><span class="time">{d(at)}</span><span class="carrier">{esc(airline)}</span></div>
      </div>''')
        else:
            _, txt, kind = e
            rows.append(f'<div class="stop {kind}">{esc(txt)}</div>')
    return f'''<div class="card">
    <div class="cardhead"><span class="price">{o["price"]}</span>{b}<span class="depdate">Departs {esc(o["date"])}</span></div>
    <div class="cardtitle">{esc(o["title"])}</div>
    <div class="timeline">{''.join(rows)}</div>
    <div class="cardnote">{esc(o["note"])}</div>
  </div>'''

cn_cards = ''.join(card(o) for o in CN)
avoid_cards = ''.join(card(o) for o in AVOID)
july_cards = ''.join(card(o) for o in AVOID_JULY)
me_cards = ''.join(card(o) for o in ME)
cmp_rows = ''.join(
    f'<tr><td class="date">{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td><td>{esc(q)}</td><td class="verdict">{esc(v)}</td></tr>'
    for a,b,c,q,v in COMPARE)

page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>London to Bali — Flight Options</title>
<style>
  :root {{
    --bg:#0d0f14; --panel:#161920; --border:#252930; --text:#e5e7eb; --muted:#9ca3af;
    --accent:#3b82f6; --green:#34d399; --amber:#fbbf24; --red:#f87171;
  }}
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{ background:var(--bg); color:var(--text); font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif; line-height:1.55; padding:32px 16px 80px; }}
  .wrap {{ max-width:920px; margin:0 auto; }}
  h1 {{ font-size:26px; font-weight:700; margin-bottom:4px; }}
  .sub {{ color:var(--muted); font-size:14px; margin-bottom:22px; }}
  .callout {{ background:var(--panel); border:1px solid var(--border); border-left:3px solid var(--accent); border-radius:8px; padding:16px 18px; margin-bottom:24px; font-size:15px; }}
  .callout strong {{ color:#fff; }}
  .tabs {{ display:flex; gap:8px; margin-bottom:26px; flex-wrap:wrap; }}
  .tab {{ background:var(--panel); border:1px solid var(--border); color:var(--muted); padding:9px 18px; border-radius:8px; font-size:14px; font-weight:600; cursor:pointer; }}
  .tab.active {{ background:rgba(59,130,246,.15); border-color:var(--accent); color:#fff; }}
  .pane {{ display:none; }} .pane.active {{ display:block; }}
  h2 {{ font-size:17px; font-weight:650; margin:30px 0 14px; padding-bottom:8px; border-bottom:1px solid var(--border); }}
  .card {{ background:var(--panel); border:1px solid var(--border); border-radius:10px; padding:18px; margin-bottom:16px; }}
  .cardhead {{ display:flex; align-items:baseline; gap:10px; flex-wrap:wrap; margin-bottom:4px; }}
  .price {{ color:var(--green); font-weight:700; font-size:22px; }}
  .depdate {{ margin-left:auto; color:var(--muted); font-size:13px; font-weight:600; }}
  .badge {{ font-size:11px; font-weight:600; padding:2px 9px; border-radius:999px; }}
  .badge.best {{ background:rgba(52,211,153,.15); color:var(--green); }}
  .badge.simple {{ background:rgba(59,130,246,.15); color:var(--accent); }}
  .badge.warn {{ background:rgba(251,191,36,.15); color:var(--amber); }}
  .cardtitle {{ font-size:15px; font-weight:600; margin-bottom:14px; }}
  .timeline {{ border-left:2px solid var(--border); margin-left:6px; padding-left:16px; }}
  .seg {{ margin-bottom:2px; }}
  .segrow {{ display:flex; gap:10px; align-items:baseline; padding:3px 0; flex-wrap:wrap; }}
  .lbl {{ font-size:11px; font-weight:700; text-transform:uppercase; letter-spacing:.05em; width:62px; flex-shrink:0; }}
  .lbl.dep {{ color:var(--accent); }} .lbl.arr {{ color:var(--green); }}
  .city {{ font-weight:600; min-width:230px; }}
  .code {{ color:var(--muted); font-weight:500; font-size:12px; }}
  .time {{ font-variant-numeric:tabular-nums; font-weight:600; }}
  .carrier {{ color:var(--muted); font-size:12px; margin-left:auto; }}
  .stop {{ font-size:13px; padding:7px 12px; margin:8px 0; border-radius:6px; }}
  .stop.layover {{ background:rgba(59,130,246,.08); color:#bfdbfe; }}
  .stop.split {{ background:rgba(251,191,36,.10); color:#fde68a; }}
  .cardnote {{ color:var(--muted); font-size:13px; margin-top:12px; }}
  table {{ width:100%; border-collapse:collapse; background:var(--panel); border:1px solid var(--border); border-radius:8px; overflow:hidden; font-size:13.5px; }}
  th {{ text-align:left; padding:10px 12px; color:var(--muted); font-weight:600; font-size:12px; text-transform:uppercase; letter-spacing:.04em; border-bottom:1px solid var(--border); }}
  td {{ padding:12px; border-bottom:1px solid var(--border); vertical-align:top; }}
  tr:last-child td {{ border-bottom:none; }}
  td.date {{ white-space:nowrap; font-weight:600; }}
  td.verdict {{ color:var(--green); }}
  ul {{ margin:10px 0 0 18px; font-size:15px; }}
  li {{ margin-bottom:10px; }}
  .tag {{ color:var(--amber); font-weight:600; }}
  .foot {{ color:var(--muted); font-size:12px; margin-top:40px; border-top:1px solid var(--border); padding-top:14px; }}
  @media (max-width:640px) {{ .city {{ min-width:0; }} .carrier {{ margin-left:72px; }} }}
</style>
</head>
<body>
<div class="wrap">
  <h1>London to Bali &mdash; Flight Options</h1>
  <div class="sub">2 passengers, one-way &middot; All prices are the TOTAL for both people &middot; All times are local &middot; Prices checked 20 July 2026 via Google Flights</div>

  <div class="callout">
    <strong>The headline:</strong> the first week of August is roughly <strong>&pound;500 cheaper</strong> than late July, and avoiding the Middle East costs nothing &mdash; the non-Gulf routings are cheaper on almost every date. Qatar Airways is &pound;2,189&ndash;&pound;2,635 for two, the most expensive airline in the whole search.
  </div>

  <div class="tabs">
    <div class="tab active" data-pane="avoid">Avoiding the Middle East</div>
    <div class="tab" data-pane="me">Via the Middle East</div>
    <div class="tab" data-pane="cmp">Head to head</div>
  </div>

  <div class="pane active" id="avoid">
    <h2>Priority: a day or two in Shanghai or Beijing</h2>
    <div class="callout">The best deliberate China stopovers found. Two things also worth knowing: the <strong>&pound;1,068 option below already gives you 20 hours in Shanghai</strong> (an evening and a morning) at the lowest price of any Shanghai routing, and the <strong>&pound;1,385 single ticket gives you 19 hours in Beijing</strong> with none of the split-ticket admin. Late July versions of these stopovers exist but cost &pound;1,758+ (Shanghai) / &pound;1,932+ (Beijing).</div>
    {cn_cards}
    <h2>First week of August &mdash; cheapest first</h2>
    {avoid_cards}
    <h2>Late July (29th&ndash;30th) &mdash; much dearer</h2>
    {july_cards}
    <h2>The hacks, and the catches</h2>
    <ul>
      <li><span class="tag">The split-ticket hack works</span> &mdash; worth &pound;300&ndash;&pound;500 in early August. The pattern: a cheap Chinese carrier to Singapore / KL / Bangkok, then a &pound;110&ndash;&pound;165-per-person budget hop (Batik Air, Scoot, or KLM&rsquo;s SIN&ndash;Bali leg).</li>
      <li><span class="tag">Separate tickets have no protection.</span> If leg 1 is delayed and you miss leg 2, nobody rebooks you for free. That is why nearly every pairing above has an overnight or a full day between the two bookings &mdash; treat the stopover as part of the holiday.</li>
      <li><span class="tag">China stopovers are fine.</span> Irish passports get 30 days visa-free in China; UK passports get 240-hour visa-free transit at Guangzhou, Shanghai, Beijing and Haikou. Either way you can leave the airport and see the city.</li>
      <li><span class="tag">Book the long leg first,</span> then the Bali hop. Prices will move.</li>
    </ul>
  </div>

  <div class="pane" id="me">
    <h2>Via Dubai / Doha &mdash; for comparison only</h2>
    <div class="callout">These all connect in the Gulf, which is ruled out for this trip &mdash; they are here purely to show what avoiding it costs (answer: nothing). Emirates via Dubai is the only competitively priced Gulf option; Qatar Airways is far dearer on every date.</div>
    {me_cards}
  </div>

  <div class="pane" id="cmp">
    <h2>Head to head, date by date</h2>
    <table>
      <thead><tr><th>Depart</th><th>Best avoiding the ME</th><th>Best via the ME (Emirates)</th><th>Qatar Airways</th><th>Verdict</th></tr></thead>
      <tbody>{cmp_rows}</tbody>
    </table>
    <h2>The voucher question</h2>
    <ul>
      <li>Qatar Airways is the <span class="tag">most expensive airline in the search</span>: &pound;2,189 for two in late July, &pound;2,613&ndash;&pound;2,635 in the August week &mdash; roughly double the best non-Gulf fares.</li>
      <li>Even applying the full &pound;1,100 voucher, the net cost is &pound;1,089 (July) or &pound;1,513+ (August). The July net would roughly match the &pound;1,007 best option &mdash; but every Qatar routing connects in Doha, which is ruled out, so the voucher cannot help on this trip. Save it for a route where Doha is acceptable.</li>
      <li>Bottom line: <span class="tag">skipping the Gulf costs you nothing</span> &mdash; the non-ME options win on price on every date except 29 July, where Emirates is &pound;28 cheaper but takes 40 hours.</li>
    </ul>
  </div>

  <div class="foot">
    Prices are totals for 2 adults, one-way, economy, sourced from Google Flights on 20 July 2026. All times shown are local to each airport. Fares are not held &mdash; recheck at booking time.
  </div>
</div>
<script>
document.querySelectorAll('.tab').forEach(t => t.addEventListener('click', () => {{
  document.querySelectorAll('.tab').forEach(x => x.classList.remove('active'));
  document.querySelectorAll('.pane').forEach(x => x.classList.remove('active'));
  t.classList.add('active');
  document.getElementById(t.dataset.pane).classList.add('active');
}}));
</script>
</body>
</html>
'''
open('/tmp/bali-site/index.html','w').write(page)
print('written', len(page), 'bytes')
