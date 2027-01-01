#!/usr/bin/env python3
"""Build notes.html - the iPad-friendly Stock Notes page for Dad.

Reads src/weekly_summaries.json (curated, sentiment-tagged weekly summaries),
src/portfolio_data.py (groups / prices / positions) and the follow-up list in
gen_stock_notes.py, and writes a single self-contained page published on the
same GitHub Pages site as the dashboard.

Usage: python3 src/gen_notes_page.py [output.html]
"""
import json, os, sys, datetime, html

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import portfolio_data as P
from gen_stock_notes import FOLLOW_UPS, week_label
import method_note
import dc_note
import re as _re


def agenda_html():
    """Markdown-ish agenda file -> HTML card for the Notes tab chip."""
    path=os.path.join(HERE,'agenda_dec10.md')
    if not os.path.exists(path): return ''
    out=['<div class="card method">']; inlist=False
    for line in open(path,encoding='utf-8'):
        line=line.rstrip('\n')
        t=html.escape(line)
        t=_re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t); t=_re.sub(r'(?<!\*)\*(?!\*)(.+?)\*',r'<i>\1</i>',t)
        if line.startswith('# '): out.append('<h2>'+t[2:]+'</h2>'); continue
        if line.startswith('## '):
            if inlist: out.append('</ul>'); inlist=False
            out.append('<h3>'+t[3:]+'</h3>'); continue
        m=_re.match(r'^(\d+)\. (.*)',line)
        if m or line.startswith('- '):
            if not inlist: out.append('<ul>'); inlist=True
            body=t[m.end(1)+2:] if m else t[2:]
            out.append('<li>'+(('<b>'+m.group(1)+'.</b> ') if m else '')+body+'</li>'); continue
        if inlist: out.append('</ul>'); inlist=False
        if line.strip(): out.append('<p>'+t+'</p>')
    if inlist: out.append('</ul>')
    out.append('</div>'); return ''.join(out)

def layers_html():
    """Hand-written HTML fragment (ai_layers.html) -> Notes tab chip."""
    path=os.path.join(HERE,'ai_layers.html')
    return open(path,encoding='utf-8').read() if os.path.exists(path) else ''

def macro_html():
    """Hand-written HTML fragment (macro.html) -> Notes tab chip."""
    path=os.path.join(HERE,'macro.html')
    return open(path,encoding='utf-8').read() if os.path.exists(path) else ''

def gates_html():
    """Hand-written HTML fragment (gates.html) -> Notes tab chip."""
    path=os.path.join(HERE,'gates.html')
    return open(path,encoding='utf-8').read() if os.path.exists(path) else ''

def perf_html():
    """Hand-written HTML fragment (perf_note.html) -> Notes tab chip."""
    path=os.path.join(HERE,'perf_note.html')
    return open(path,encoding='utf-8').read() if os.path.exists(path) else ''

def pline_html():
    """Hand-written HTML fragment (pline_note.html) -> Notes tab chip."""
    path=os.path.join(HERE,'pline_note.html')
    return open(path,encoding='utf-8').read() if os.path.exists(path) else ''

def fcf_html():
    """Hand-written HTML fragment (fcf_note.html) -> Notes tab chip (filed 28 Nov 2026)."""
    path=os.path.join(HERE,'fcf_note.html')
    return open(path,encoding='utf-8').read() if os.path.exists(path) else ''

def roic_html():
    """Hand-written HTML fragment (roic_note.html) -> Notes tab chip (filed 28 Nov 2026)."""
    path=os.path.join(HERE,'roic_note.html')
    return open(path,encoding='utf-8').read() if os.path.exists(path) else ''

def nvda_html():
    """Hand-written HTML fragment (nvda_note.html) -> Notes tab chip (filed 10 Dec 2026)."""
    path=os.path.join(HERE,'nvda_note.html')
    return open(path,encoding='utf-8').read() if os.path.exists(path) else '<div class="card">NVDA calendar not found.</div>'

def ant_html():
    """Hand-written HTML fragment (ant_note.html) -> Notes tab chip (filed 12 Dec 2026). FACTS ONLY - never a view (Anthropic conflict)."""
    path=os.path.join(HERE,'ant_note.html')
    return open(path,encoding='utf-8').read() if os.path.exists(path) else '<div class="card">ANT note not found.</div>'

def hyspread_html():
    """Hand-written HTML fragment (hyspread_note.html) -> Notes tab chip (filed 12 Dec 2026)."""
    path=os.path.join(HERE,'hyspread_note.html')
    return open(path,encoding='utf-8').read() if os.path.exists(path) else '<div class="card">High-yield spread note not found.</div>'

def plan2027_html():
    """Hand-written HTML fragment (plan2027_note.html) -> Notes tab chip (filed 2 Jan 2027)."""
    path=os.path.join(HERE,'plan2027_note.html')
    return open(path,encoding='utf-8').read() if os.path.exists(path) else ''

def expat_html():
    """Hand-written HTML fragment (expat_note.html) -> Notes tab chip (filed 28 Nov 2026)."""
    path=os.path.join(HERE,'expat_note.html')
    return open(path,encoding='utf-8').read() if os.path.exists(path) else ''

def rules_html():
    """Hand-written HTML fragment (rules_sheet.html) -> Notes tab chip."""
    path=os.path.join(HERE,'rules_sheet.html')
    return open(path,encoding='utf-8').read() if os.path.exists(path) else ''

def decisions_html():
    """Every approval / standing decision (P.APPROVALS). The page hides the last month, which the dashboard shows."""
    out = ['<div class="card method"><h2>Decision history</h2><p>Approvals and standing decisions older than one month. '
           'Newer ones are on the <a href="index.html">dashboard</a> Overview and move here by themselves.</p>']
    for a in reversed(P.APPROVALS):
        out.append('<div class="dec" data-d="%s"><h3>%s</h3><p class="by">%s</p><p>%s</p><table><tr><th>Item</th><th>What was decided</th><th>Due</th></tr>'
                   % (a['d'], a['title'], a['by'], a['why']))
        for i in a['items']:
            out.append('<tr><td><b>%s</b></td><td>%s</td><td>%s</td></tr>' % (i['k'], i['text'], i.get('due') or '-'))
        out.append('</table>')
        if a.get('after'):
            out.append('<p><b>What happened next:</b> %s</p>' % a['after'])
        out.append('</div>')
    out.append('</div>')
    return ''.join(out)


def risk_html():
    """Risk sensitivity panel, moved off the dashboard 16 Dec 2026. Data: P.RISK (jobs/risk_sensitivity.py, monthly)."""
    R = P.RISK
    n = lambda v, d=2, s='': '-' if v is None else ('%.*f' % (d, v)) + s
    sg = lambda v, d=2, s='': '-' if v is None else ('%+.*f' % (d, v)) + s
    out = ['<div class="card method"><h2>Risk sensitivity</h2><p>How much our holdings move when the S&amp;P 500 or the 10-year yield moves. '
           'Daily closes %s to %s (%s days), calculated %s, refreshed monthly.</p>' % (R['from'], R['to'], R['days'], R['asof'])]
    out.append('<table><tr><th>Portfolio beta</th><th>Bad-day beta</th><th>Rate effect per +0.10 pt</th><th>10-year used</th></tr>'
               '<tr><td><b>%s</b></td><td><b>%s</b></td><td><b>%s</b></td><td>%s</td></tr></table>'
               % (n(R['beta']), n(R['downBeta']), sg(R['rate'], 2, '%'), n(R['ust10'], 2, '%')))
    out.append('<p><b>Beta 1.5</b> = when the S&amp;P 500 moves 1%, the stock has typically moved 1.5% the same way. <b>Bad-day beta</b> = the same, only on days the S&amp;P 500 fell. '
               '<b>Rate</b> = % move per +0.10 point in the 10-year yield, market held constant. <b>Fit</b> = how much of the daily moves the S&amp;P 500 explains. '
               'These describe the past, they do not predict prices.</p>')
    out.append('<h3>Scenarios on $%s</h3><table><tr><th>Scenario</th><th>Est. change</th><th>Dollars</th></tr>' % format(R['holdUSD'], ','))
    for s in R['scen']:
        out.append('<tr><td>S&amp;P 500 %+g%%%s</td><td class="%s">%+.1f%%</td><td>%s$%s</td></tr>'
                   % (s['spx'], ', 10-year +%g pt' % s['ust'] if s['ust'] else '', 'neg' if s['pct'] < 0 else 'pos', s['pct'], '-' if s['usd'] < 0 else '+', format(abs(s['usd']), ',')))
    out.append('</table><h3>By stock</h3><div style="overflow-x:auto"><table><tr><th>Stock</th><th>Weight</th><th>Beta</th><th>Bad-day beta</th><th>Rate</th><th>Volatility</th><th>Fit</th><th>Days</th><th>Confidence</th></tr>')
    for r in R['rows']:
        conf = '-' if r['beta'] is None else ('fair' if r['n'] >= 30 and (r['r2'] or 0) >= 15 else 'low')
        pc = lambda v: '-' if v is None else '%s%%' % v
        out.append('<tr>' + ''.join('<td>%s</td>' % c for c in ('<b>%s</b>' % r['t'], n(r['w'], 1, '%'), n(r['beta']), n(r['downBeta']), sg(r['rate'], 2, '%'), pc(r['vol']), pc(r['r2']), r['n'], conf)) + '</tr>')
    out.append('</table></div><p>\u26a0\ufe0f %s</p></div>' % R['note'])
    return ''.join(out)


def _ov(v):
    """Company overview record; tolerates the older plain-string format."""
    if isinstance(v, str):
        return {'short': v}
    return v or {}


def _facts(o):
    bits = []
    if o.get('founded'):
        bits.append('Founded ' + o['founded'])
    if o.get('hq'):
        bits.append(o['hq'])
    if o.get('employees'):
        bits.append(o['employees'] + ' employees')
    return ' \u00b7 '.join(bits)


def build(out_path):
    weekly = json.load(open(os.path.join(HERE, 'weekly_summaries.json')))
    ovpath = os.path.join(HERE, 'company_overviews.json')
    overviews = json.load(open(ovpath)) if os.path.exists(ovpath) else {}
    stocks = []
    for s in sorted(P.STOCKS, key=lambda x: x['t']):
        t = s['t']
        pos = P.POS.get(t, {})
        weeks = sorted(weekly.get(t, []), key=lambda w: w['week'], reverse=True)
        stocks.append({
            't': t, 'name': s['name'], 'g': P.GROUPS[s['g']],
            'desc': _ov(overviews.get(t)).get('short', ''),
            'facts': _facts(_ov(overviews.get(t))),
            'ops': _ov(overviews.get(t)).get('operations', ''),
            'mis': _ov(overviews.get(t)).get('mission', ''),
            'held': bool(pos.get('shares')),
            'sh': pos.get('shares'), 'cost': pos.get('cost'), 'bud': pos.get('budget'),
            'px': s.get('price'), 'pxd': s.get('pxd'),
            'weeks': [{'w': w['week'], 'label': week_label(w['week']),
                       'pts': w['points']} for w in weeks],
        })
    # Sold names that are no longer on the board keep their notes visible.
    onb = {s['t'] for s in P.STOCKS}
    last = {}
    for r in getattr(P, 'SOLD', []):
        if r['t'] not in onb:
            last[r['t']] = r
    for t in sorted(last):
        if not weekly.get(t):
            continue
        r = last[t]
        weeks = sorted(weekly.get(t, []), key=lambda w: w['week'], reverse=True)
        gl = r.get('glUSD')
        stocks.append({
            't': t, 'name': 'Sold ' + str(r.get('lastDate', '')) + ((' - realised -$%s' if gl < 0 else ' - realised +$%s') % format(abs(round(gl)), ',') if gl is not None else ''),
            'g': 'Sold - no longer on the board',
            'desc': _ov(overviews.get(t)).get('short', ''),
            'facts': _facts(_ov(overviews.get(t))),
            'ops': _ov(overviews.get(t)).get('operations', ''),
            'mis': _ov(overviews.get(t)).get('mission', ''),
            'held': False, 'sh': None, 'cost': None, 'bud': None, 'px': None, 'pxd': None,
            'weeks': [{'w': w['week'], 'label': week_label(w['week']),
                       'pts': w['points']} for w in weeks],
        })
    fups = [{'t': f[0], 'type': f[1], 'text': f[2], 'raised': f[3]} for f in FOLLOW_UPS]
    today = datetime.date.today().strftime('%b %d, %Y')
    data = json.dumps({'stocks': stocks, 'fups': fups, 'gen': today, 'method': method_note.build(P), 'agenda': agenda_html(), 'decisions': decisions_html(), 'risk': risk_html(), 'layers': layers_html(), 'macro': macro_html(), 'gates': gates_html(), 'perf': perf_html(), 'rules': rules_html(), 'pline': pline_html(), 'fcf': fcf_html(), 'roic': roic_html(), 'dc': dc_note.build(P), 'expat': expat_html(), 'nvda': nvda_html(), 'ant': ant_html(), 'hy': hyspread_html(), 'plan27': plan2027_html()},
                      ensure_ascii=False).replace('</', '<\\/')

    page = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex,nofollow,noarchive">
<title>P4 Stock Notes</title>
<style>
:root{--green:#1e7b34;--red:#c00000;--ink:#1a1a2e;--mut:#667;--bg:#f4f6fa;--card:#fff;--line:#dde3ee;--blue:#1f3864}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 -apple-system,"Segoe UI",Roboto,Arial,sans-serif}
header{background:var(--blue);color:#fff;padding:14px 16px;position:sticky;top:0;z-index:5}
header h1{margin:0;font-size:22px}
header .sub{font-size:13px;opacity:.85;margin-top:2px}
header a{color:#cfe0ff}
.card.method table{border-collapse:collapse;width:100%;font-size:15px;margin:6px 0 12px}
.card.method th,.card.method td{border:1px solid var(--line);padding:5px 7px;text-align:left;vertical-align:top}
.card.method th{background:#eef2f9}
.card.method h3{margin:16px 0 6px;font-size:17px;color:var(--blue)}
.card.method .pos{color:var(--green);font-weight:600}
.card.method .neg{color:var(--red);font-weight:600}
.card.method ol{padding-left:20px}
.layers .sub{color:var(--mut);font-size:15px}
.layers .stack{display:flex;flex-direction:column;gap:6px;margin:10px 0 16px}
.layers .layer{display:flex;border:1px solid var(--line);border-radius:8px;overflow:hidden}
.layers .ln{flex:0 0 130px;padding:8px 10px;font-weight:700;font-size:14px;color:#fff;background:var(--blue)}
.layers .lb{padding:8px 10px;font-size:15px;line-height:1.45}
.layers .l4 .ln{background:#7a3e9d}.layers .l3 .ln{background:#1f6fb2}.layers .l2 .ln{background:#1e7b34}.layers .l1 .ln{background:#b35a00}.layers .l0 .ln{background:#555}
.macro .sub{color:var(--mut);font-size:15px}

@media(max-width:520px){.layers .layer{flex-direction:column}.layers .ln{flex:none}}
.wrap{max-width:860px;margin:0 auto;padding:14px}
#search{width:100%;font-size:22px;padding:14px 16px;border:2px solid var(--line);border-radius:14px;background:var(--card);margin:4px 0 12px}
#search:focus{outline:none;border-color:var(--blue)}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:10px}
.chip{border:1.5px solid var(--line);background:var(--card);border-radius:20px;padding:8px 14px;font-size:15px;cursor:pointer;user-select:none}
.chip.on{background:var(--blue);color:#fff;border-color:var(--blue)}
.chip.warn.on{background:var(--red);border-color:var(--red)}
.groupname{font-size:13px;font-weight:700;color:var(--mut);text-transform:uppercase;letter-spacing:.4px;margin:14px 2px 6px}
.tk{display:flex;flex-wrap:wrap;gap:8px}
.tkbtn{border:1.5px solid var(--line);background:var(--card);border-radius:12px;padding:10px 14px;font-size:17px;font-weight:700;cursor:pointer;min-width:76px;text-align:center}
.tkbtn small{display:block;font-weight:400;font-size:11px;color:var(--mut)}
.tkbtn.held{border-color:var(--green);box-shadow:inset 0 0 0 1px var(--green)}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px;margin:12px 0}
.card h2{margin:0 0 2px;font-size:24px}
.card .meta{color:var(--mut);font-size:14px;margin-bottom:8px}
.desc{background:#eaf1fb;border-left:5px solid var(--blue);border-radius:0 12px 12px 0;padding:12px 14px;margin:4px 0 10px;font-size:17px;line-height:1.5;color:#1c2b45}
.desc b{display:block;font-size:12px;letter-spacing:.5px;text-transform:uppercase;color:var(--blue);margin-bottom:3px;font-weight:700}
.desc .facts{margin-top:8px;font-size:14px;font-weight:700;color:var(--blue)}
.desc p{margin:1px 0 0;font-size:16px;line-height:1.5}
.desc b.sub{margin-top:12px}
.badge{display:inline-block;background:#e7f3ea;color:var(--green);font-size:13px;font-weight:700;border-radius:8px;padding:2px 8px;margin-left:6px}
.wk{border-top:1px solid var(--line);padding:10px 0 2px;margin-top:8px}
.wk h3{margin:0 0 6px;font-size:15px;color:var(--blue)}
.pt{margin:6px 0;padding-left:26px;position:relative;font-size:16px}
.pt:before{position:absolute;left:0;top:0;font-weight:700}
.pt.p{color:var(--green)}.pt.p:before{content:"▲"}
.pt.n{color:var(--red)}.pt.n:before{content:"▼"}
.pt.w{color:var(--red);font-weight:700}.pt.w:before{content:"⚠"}
.pt.z{color:var(--ink)}.pt.z:before{content:"•";color:var(--mut)}
#back{display:none;margin:8px 0;font-size:18px;background:var(--card);border:1.5px solid var(--line);border-radius:12px;padding:10px 18px;cursor:pointer}
.empty{color:var(--mut);font-style:italic}
.fup{border-left:4px solid var(--red);padding:8px 12px;margin:8px 0;background:var(--card);border-radius:0 10px 10px 0;font-size:15px}
.fup b{color:var(--blue)}
footer{color:var(--mut);font-size:12px;text-align:center;padding:20px}
@media(max-width:480px){body{font-size:16px}.card h2{font-size:21px}}
</style>
</head>
<body>
<header>
  <h1>Stock Notes</h1>
  <div class="sub">Claude's comments on every stock, week by week · updated __GEN__ · <a href="index.html">back to dashboard</a></div>
</header>
<div class="wrap">
  <input id="search" type="search" placeholder="Type a stock symbol or name..." autocomplete="off">
  <div class="chips">
    <div class="chip on" data-f="all">All stocks</div>
    <div class="chip" data-f="held">Only stocks we own</div>
    <div class="chip warn" data-f="warn">⚠ Red flags</div>
    <div class="chip" data-f="fup">Open follow-ups</div>
    <div class="chip" data-f="method">How we rank stocks</div>
    <div class="chip" data-f="decisions">Decision history</div>
    <div class="chip" data-f="risk">Risk sensitivity</div>
    <div class="chip" data-f="agenda">10 Dec agenda</div>
    <div class="chip" data-f="layers">AI layers: who sells what</div>
    <div class="chip" data-f="macro">MACRO</div>
    <div class="chip" data-f="pline">Price line calculation</div>
    <div class="chip" data-f="fcf">FCF margin</div>
    <div class="chip" data-f="nvda">NVDA calendar</div>
    <div class="chip" data-f="ant">ANT (Anthropic) facts</div>
    <div class="chip" data-f="hy">High-yield spread (8% line)</div>
    <div class="chip" data-f="plan27">2027 plan ($50,000)</div>
    <div class="chip" data-f="roic">ROIC method</div>
    <div class="chip" data-f="dc">Data-centre exposure</div>
    <div class="chip" data-f="expat">Expats leaving Bangkok (P2)</div>
    <div class="chip" data-f="rules">All rules on one sheet</div>
    <div class="chip" data-f="gates">Rate gates</div>
    <div class="chip" data-f="perf">Performance &amp; 2× goal</div>
  </div>
  <button id="back">‹ Back to all stocks</button>
  <div id="out"></div>
</div>
<footer>Analytical commentary, not licensed investment advice. Salee places every order himself.<br>
Each note is a snapshot of its week - always check the date before acting on it.</footer>
<script>
const DATA = __DATA__;
const out = document.getElementById('out'), q = document.getElementById('search'),
      back = document.getElementById('back');
let filter = 'all';
const esc = s => String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const cls = {'+':'p','-':'n','!':'w','0':'z'};
const money = v => v == null ? '' : '$' + Math.round(v).toLocaleString();

function ptHtml(p){ return '<div class="pt '+(cls[p.s]||'z')+'">'+esc(p.text)+'</div>'; }

function cardHtml(s, weeksToShow){
  let h = '<div class="card"><h2>'+s.t+(s.held?'<span class="badge">WE OWN '+(s.sh||'')+' sh</span>':'')+'</h2>';
  h += '<div class="meta">'+esc(s.name)+' · '+esc(s.g);
  if(s.px!=null) h += ' · last close $'+s.px.toLocaleString()+(s.pxd?' ('+s.pxd+')':'');
  if(s.held) h += ' · cost '+money(s.cost)+(s.bud?' · budget '+money(s.bud):'');
  h += '</div>';
  if(s.desc || s.ops){
    h += '<div class="desc"><b>What this company does</b>'+esc(s.desc);
    if(s.facts) h += '<div class="facts">'+esc(s.facts)+'</div>';
    if(s.ops) h += '<b class="sub">Operations</b><p>'+esc(s.ops)+'</p>';
    if(s.mis) h += '<b class="sub">Vision</b><p>'+esc(s.mis)+'</p>';
    h += '</div>';
  }
  const wk = weeksToShow || s.weeks;
  if(!wk.length) h += '<div class="empty">No comments on record yet for this stock.</div>';
  for(const w of wk){
    h += '<div class="wk"><h3>Week of '+w.label+'</h3>'+w.pts.map(ptHtml).join('')+'</div>';
  }
  return h+'</div>';
}

function groupsView(list){
  const by = {};
  for(const s of list){ (by[s.g] = by[s.g] || []).push(s); }
  let h='';
  for(const g of Object.keys(by).sort()){
    h += '<div class="groupname">'+esc(g)+'</div><div class="tk">';
    for(const s of by[g]) h += '<button class="tkbtn'+(s.held?' held':'')+'" data-t="'+s.t+'">'+s.t+'<small>'+esc(s.name.slice(0,14))+'</small></button>';
    h += '</div>';
  }
  return h || '<div class="empty">Nothing matches.</div>';
}

function render(){
  const term = q.value.trim().toUpperCase();
  back.style.display='none';
  if(filter==='method'){ out.innerHTML = DATA.method; return; }
  if(filter==='decisions'){
    out.innerHTML = DATA.decisions;
    const cut = new Date(); cut.setHours(0,0,0,0); cut.setMonth(cut.getMonth()-1);   /* same cut-off as renderApprovals in index.html */
    out.querySelectorAll('.dec').forEach(e => { if(new Date(e.dataset.d+'T00:00:00') >= cut) e.remove(); });
    return;
  }
  if(filter==='risk'){ out.innerHTML = DATA.risk; return; }
  if(filter==='agenda'){ out.innerHTML = DATA.agenda; return; }
  if(filter==='layers'){ out.innerHTML = DATA.layers; return; }
  if(filter==='macro'){ out.innerHTML = DATA.macro; return; }
  if(filter==='gates'){ out.innerHTML = DATA.gates; return; }
  if(filter==='rules'){ out.innerHTML = DATA.rules; return; }
  if(filter==='pline'){ out.innerHTML = DATA.pline; return; }
  if(filter==='fcf'){ out.innerHTML = DATA.fcf; return; }
  if(filter==='roic'){ out.innerHTML = DATA.roic; return; }
  if(filter==='dc'){ out.innerHTML = DATA.dc; return; }
  if(filter==='expat'){ out.innerHTML = DATA.expat; return; }
  if(filter==='nvda'){ out.innerHTML = DATA.nvda; return; }
  if(filter==='ant'){ out.innerHTML = DATA.ant; return; }
  if(filter==='hy'){ out.innerHTML = DATA.hy; return; }
  if(filter==='plan27'){ out.innerHTML = DATA.plan27; return; }
  if(filter==='perf'){ out.innerHTML = DATA.perf; return; }
  if(filter==='fup'){
    out.innerHTML = DATA.fups.map(f => '<div class="fup"><b>'+esc(f.t)+'</b> · '+esc(f.type)+' · raised '+esc(f.raised)+'<br>'+esc(f.text)+'</div>').join('');
    return;
  }
  if(filter==='warn'){
    let h='';
    for(const s of DATA.stocks){
      const wk = s.weeks.map(w => ({label:w.label, pts:w.pts.filter(p=>p.s==='!'||p.s==='-')})).filter(w=>w.pts.length);
      if(wk.length && (!term || s.t.includes(term) || s.name.toUpperCase().includes(term))) h += cardHtml(s, wk);
    }
    out.innerHTML = h || '<div class="empty">No red flags match.</div>';
    return;
  }
  let list = DATA.stocks;
  if(filter==='held') list = list.filter(s=>s.held);
  if(term){
    const hit = list.filter(s => s.t.includes(term) || s.name.toUpperCase().includes(term));
    if(hit.length===1 || (hit.length && hit[0].t===term)){ out.innerHTML = hit.map(s=>cardHtml(s)).join(''); return; }
    out.innerHTML = groupsView(hit);
    return;
  }
  out.innerHTML = groupsView(list);
}

out.addEventListener('click', e=>{
  const b = e.target.closest('.tkbtn'); if(!b) return;
  const s = DATA.stocks.find(x=>x.t===b.dataset.t);
  out.innerHTML = cardHtml(s);
  back.style.display='inline-block';
  window.scrollTo({top:0});
});
back.addEventListener('click', ()=>{ q.value=''; render(); });
q.addEventListener('input', render);
document.querySelectorAll('.chip').forEach(c=>c.addEventListener('click', ()=>{
  document.querySelectorAll('.chip').forEach(x=>x.classList.remove('on'));
  c.classList.add('on'); filter=c.dataset.f; render();
}));
/* links such as notes.html#decisions open that chip */
const openHash = () => { const c=[...document.querySelectorAll('.chip')].find(x=>x.dataset.f===location.hash.slice(1)); if(c) c.click(); };
render(); openHash(); window.addEventListener('hashchange', openHash);
</script>
</body>
</html>"""
    page = page.replace('__GEN__', today).replace('__DATA__', data)
    open(out_path, 'w').write(page)
    return len(stocks), sum(len(s['weeks']) for s in stocks)

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(REPO, 'notes.html')
    n, w = build(os.path.abspath(out))
    print(f'{out} written: {n} stocks, {w} ticker-weeks')
