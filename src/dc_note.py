"""AI data-centre exposure note for the Notes tab (filed 29 Nov 2026 at Salee's request).

Maps every board name (held and watch) to an area of the AI data-centre slide (#119) and shows
market cap, our cost, our value, gain/loss and weight. Rebuilt from live board data every time
notes.html is generated; the area mapping below is fixed and must be extended when a name is added.
"""
import html

AREAS = [
    ('1. Grid power (generation)', ['VST', 'CEG', 'FSLR', 'BE', 'BWXT']),
    ('2. Grid equipment, substation, power distribution', ['GEV', 'ETN']),
    ('3. Backup generators', ['CAT']),
    ('4. UPS, power racks, liquid cooling', ['VRT']),
    ('5. Building and electrical construction', ['PWR', 'STRL']),
    ('6. GPU / CPU', ['NVDA', 'AMD', 'ARM']),
    ('7. Custom AI chips, switch chips, power chips', ['AVGO', 'MRVL', 'MPWR']),
    ('8. Memory and storage', ['MU', 'SNDK', 'STX']),
    ('9. Network switches', ['ANET']),
    ('10. Optics, cables, connectors', ['APH', 'CRDO', 'LITE', 'ALAB', 'COHR', 'CIEN', 'GLW', 'FN']),
    ('11. Chip manufacturing and design tools', ['TSM', 'ASML', 'AMAT', 'LRCX', 'KLAC', 'TER', 'CDNS', 'SNPS', 'TSEM']),
    ('12. Data-centre owners', ['GOOGL', 'MSFT', 'AMZN', 'META', 'ORCL', 'SPCX']),
]
OWNERS = '12. Data-centre owners'


def _m(v):
    return '$' + format(int(round(v)), ',')


def _sm(v):
    return ('+' if v >= 0 else '−') + '$' + format(int(round(abs(v))), ',')


def _cap(b):
    return '$' + format(int(round(b)), ',') + 'B'


def _cls(v):
    return 'pos' if v > 0 else ('neg' if v < 0 else '')


def build(P):
    e = html.escape
    S = {s['t']: s for s in P.STOCKS}
    held = {t: p for t, p in P.POS.items() if p.get('shares') and t in S}
    tot = sum(p['shares'] * S[t]['price'] for t, p in held.items())
    asof = max((s.get('pxd') or '') for s in P.STOCKS)
    rows = []          # per area: name, mcap, cost, mv
    detail = []
    mapped = set()
    for name, ts in AREAS:
        amc = ac = amv = 0.0
        for t in ts:
            s = S.get(t)
            if not s:
                continue
            mapped.add(t)
            mc = s.get('mcapB') or 0
            amc += mc
            lab = e(s['name']) + ' (' + e(t) + ')'
            if t in held:
                c = held[t]['cost']; mv = held[t]['shares'] * s['price']
                ac += c; amv += mv
                detail.append((name, '<b>' + lab + '</b>', _cap(mc), _m(c), _m(mv),
                               '<span class="%s">%+.1f%%</span>' % (_cls(mv - c), (mv / c - 1) * 100),
                               '%.1f%%' % (mv / tot * 100)))
            else:
                detail.append((name, lab + ' <span style="color:var(--mut)">watch</span>', _cap(mc), '', '', '', ''))
        rows.append((name, amc, ac, amv))
    ex = [r for r in rows if r[0] != OWNERS]
    mc_ex = sum(r[1] for r in ex); mv_ex = sum(r[3] for r in ex); c_ex = sum(r[2] for r in ex)
    mc_all = sum(r[1] for r in rows); mv_all = sum(r[3] for r in rows); c_all = sum(r[2] for r in rows)
    other = sorted([(held[t]['shares'] * S[t]['price'], t) for t in held if t not in mapped], reverse=True)
    oth = sum(v for v, _ in other)
    pw = [r for r in rows if r[0][:2] in ('1.', '2.', '3.', '4.')]

    H = ['<div class="card method macro plnote">']
    H.append('<h2>AI data centre - where our money sits</h2>')
    H.append('<p class="sub">Filed 29 Nov 2026 at Salee\'s request, from slide #119 (Large-Scale AI Data Center Architecture). '
             'Rebuilt from board data each time this page is generated - prices of ' + e(asof) + '. '
             'Held and watch names, mapped to the areas of the slide.</p>')
    H.append('<p><b>%.0f%% of our stock money sits somewhere on that slide.</b> Of %s in stocks, %s is in companies that power, cool, '
             'equip, supply or own AI data centres. Leaving out the big owners, it is still %.0f%%.</p>'
             % (mv_all / tot * 100, _m(tot), _m(mv_all), mv_ex / tot * 100))

    H.append('<h3>1. By area</h3>')
    H.append('<p>The last two columns compare each area\'s share of total market size with its share of our money, '
             'both worked out across areas 1-11 only (owners excluded).</p>')
    H.append('<div style="overflow-x:auto"><table><tr><th>Area on the slide</th><th>Market size of our names</th><th>Our cost</th>'
             '<th>Our value now</th><th>Gain / loss</th><th>% of our stocks</th><th>Share of market size</th><th>Share of our money</th></tr>')
    for name, amc, ac, amv in rows:
        own = name == OWNERS
        if own:
            H.append('<tr><td><b>Areas 1-11</b></td><td><b>%s</b></td><td><b>%s</b></td><td><b>%s</b></td><td><b><span class="%s">%s</span></b></td><td><b>%.1f%%</b></td><td>100%%</td><td>100%%</td></tr>'
                     % (_cap(mc_ex), _m(c_ex), _m(mv_ex), _cls(mv_ex - c_ex), _sm(mv_ex - c_ex), mv_ex / tot * 100))
        H.append('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%.1f%%</td><td>%s</td><td>%s</td></tr>' % (
            e(name), _cap(amc), _m(ac), _m(amv),
            ('<span class="%s">%s</span>' % (_cls(amv - ac), _sm(amv - ac))) if ac else '—',
            amv / tot * 100,
            '' if own else '%.1f%%' % (amc / mc_ex * 100),
            '' if own else '%.1f%%' % (amv / mv_ex * 100)))
    H.append('<tr><td><b>All data-centre names</b></td><td><b>%s</b></td><td><b>%s</b></td><td><b>%s</b></td><td><b><span class="%s">%s</span></b></td><td><b>%.1f%%</b></td><td></td><td></td></tr>'
             % (_cap(mc_all), _m(c_all), _m(mv_all), _cls(mv_all - c_all), _sm(mv_all - c_all), mv_all / tot * 100))
    H.append('</table></div>')
    H.append('<p class="sub">Market size counts only the names on our board (held and watch), and it is each company\'s whole value, '
             'including business that has nothing to do with data centres (Caterpillar\'s machinery, Amazon\'s shopping).</p>')

    H.append('<h3>2. Company list</h3>')
    H.append('<p><b>Bold</b> = we hold it. "watch" = watch list, no shares.</p>')
    H.append('<div style="overflow-x:auto"><table><tr><th>Area</th><th>Company</th><th>Market cap</th><th>Our cost</th><th>Our value</th><th>Gain / loss</th><th>% of our stocks</th></tr>')
    last = None
    for a, lab, mc, c, mv, gl, w in detail:
        H.append('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
                 % (('<b>' + e(a) + '</b>') if a != last else '', lab, mc, c, mv, gl, w))
        last = a
    H.append('</table></div>')
    H.append('<p>Vertiv is our only name covering both UPS and liquid cooling, so it is counted once. Nothing on the board makes the '
             'chillers and cooling towers on the roof. Trane (TT) is on the 10 Dec list as a candidate for that gap.</p>')
    if other:
        H.append('<p>Outside this chain: %s (%.1f%% of stocks) in %s.</p>'
                 % (_m(oth), oth / tot * 100, ', '.join(e(S[t]['name']) for _, t in other)))

    H.append('<h3>3. Our money against market size (areas 1-11)</h3>')
    def sh(prefixes):
        rr = [r for r in ex if r[0].split('.')[0] in prefixes]
        return sum(r[1] for r in rr) / mc_ex * 100, sum(r[3] for r in rr) / mv_ex * 100
    for label, pre in (('Power (areas 1-4)', ('1', '2', '3', '4')), ('Optics and switches (areas 9-10)', ('9', '10')),
                       ('GPU / CPU (area 6)', ('6',)), ('Chip manufacturing (area 11)', ('11',)),
                       ('Memory and storage (area 8)', ('8',)), ('Construction (area 5)', ('5',))):
        a, b = sh(pre)
        word = 'overweight' if b > a * 1.25 else ('underweight' if b < a * 0.8 else 'in line')
        H.append('<div class="pt z"><b>%s:</b> %.0f%% of market size, %.0f%% of our money - %s.</div>' % (e(label), a, b, word))
    H.append('<p class="sub">Power cost %s, value %s.</p>' % (_m(sum(r[2] for r in pw)), _m(sum(r[3] for r in pw))))
    H.append('<div class="empty">Analytical commentary, not licensed investment advice.</div></div>')
    return ''.join(H)
