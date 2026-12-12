#!/usr/bin/env python3
"""Query the Sanātana Dharma Compendium archive (data/compendium.db). Public domain (CC0).

Usage:
  python3 query.py day <1..365>        the Daily Path entry for a day of the year-long path
  python3 query.py ref <ID>            a verse, section or practice: "BG 2.47", "RV 10.129.1", "PG-R M-14", "PG-D W12.3", or a raw id (bg-2-47)
  python3 query.py search <term> [N]   full-text search (diacritics optional: "pranayama" finds "prāṇāyāma")
  python3 query.py mantra <1..60>      one of the sixty core mantras (Devanagari, IAST, meaning)
  python3 query.py glossary <term>     look up a Sanskrit term (diacritics optional)
"""
import sys, os, re, json, sqlite3, textwrap, unicodedata
DB=os.path.join(os.path.dirname(os.path.abspath(__file__)),'data','compendium.db')
con=sqlite3.connect(DB); con.row_factory=sqlite3.Row
SIG=json.loads(con.execute("SELECT value FROM meta WHERE key='sigla'").fetchone()[0])
W=88
def wrap(t,ind=''):
    return '\n'.join(textwrap.fill(l,W,initial_indent=ind,subsequent_indent=ind) if l.strip() else '' for l in str(t).split('\n'))
def key(t):
    t=unicodedata.normalize('NFD',t.lower()); return ''.join(c for c in t if not unicodedata.combining(c))
def exists(i): return con.execute('SELECT 1 FROM records WHERE id=?',(i,)).fetchone() is not None
def resolve(ref):
    ref=ref.strip()
    if exists(ref): return ref
    m=re.match(r'^PG-R\s+§?(\S+)$',ref,re.I)
    if m: return 'pgr-'+m.group(1).lower() if exists('pgr-'+m.group(1).lower()) else None
    m=re.match(r'^PG-D\s+W(\d+)\.(\d+)$',ref,re.I)
    if m: return f'pgd-w{int(m.group(1)):02d}-d{int(m.group(2)):02d}'
    if re.match(r'^PG-D\s+Day\s*365$',ref,re.I): return 'pgd-d365'
    m=re.match(r'^(\S+)\s+(.+)$',ref)
    if not m: return None
    sig,loc=m.groups(); pre=SIG.get(sig) or SIG.get(sig.upper()) or next((v for k,v in SIG.items() if k.lower()==sig.lower()),None)
    if not pre: return None
    parts=re.split(r'[.\s]+',loc.strip()); cand=pre+'-'+'-'.join(p.lower() for p in parts)
    if exists(cand): return cand
    if parts[-1].isdigit():
        parent=pre+('-'+'-'.join(parts[:-1]) if len(parts)>1 else ''); n=int(parts[-1])
        r=con.execute('SELECT id FROM verses WHERE parent=? AND range_lo<=? AND range_hi>=? LIMIT 1',(parent,n,n)).fetchone()
        if r: return r[0]
    return None
def book(k): return con.execute('SELECT title FROM books WHERE key=?',(k,)).fetchone()[0]
def show_record(i):
    r=con.execute('SELECT * FROM records WHERE id=?',(i,)).fetchone()
    print(f'[{i}]  {book(r["book_key"])}')
    if r['tag'] in ('@v','@restored'):
        v=con.execute('SELECT * FROM verses WHERE id=?',(i,)).fetchone()
        print(wrap(f'{v["num"]}. {v["text"]}'))
        if v['note']: print(wrap('Note: '+v['note'],'  '))
    else:
        print(wrap(r['text']))
        HEAD=('@book','@chap','@sec','@day','@entry')
        if r['tag'] in HEAD:
            lvl=HEAD.index(r['tag'])
            for x in con.execute('SELECT * FROM records WHERE seq>? AND book_key=? ORDER BY seq LIMIT 60',(r['seq'],r['book_key'])):
                if x['tag'] in HEAD and HEAD.index(x['tag'])<=lvl: break
                pre=(x['label']+'. ') if x['label'] else ''
                print(wrap(pre+x['text'],'  '))
    back=con.execute('SELECT DISTINCT src_anchor FROM xrefs WHERE target_id=? LIMIT 8',(i,)).fetchall()
    if back: print('\nCited from: '+', '.join(b[0] for b in back if b[0]))
def cmd_day(n):
    d=con.execute('SELECT * FROM daily_path WHERE day=?',(int(n),)).fetchone()
    if not d: sys.exit('day must be 1..365')
    print(f'Day {d["day"]} of 365  [{d["id"]}]  Week {d["week"]}, day {d["weekday"]}\n{d["title"]}\n')
    for k in ('reading','practice','mantra'): print(wrap(f'{k.capitalize()}: {d[k]}'))
    if d['mantra_devanagari']: print('  '+d['mantra_devanagari'].replace(' // ',' //\n  ')); print('  '+d['mantra_iast']); print(wrap(d['mantra_meaning'],'  '))
    print(wrap(f'Reflection: {d["reflection"]}'))
def cmd_ref(ref):
    i=resolve(ref)
    if not i: sys.exit(f'No record for {ref!r}')
    show_record(i)
def cmd_search(term,n=10):
    q=' '.join('"'+w.replace('"','')+'"' for w in term.split())
    rows=con.execute('SELECT anchor,book_key,tag,snippet(fts,3,"[","]","…",18) s FROM fts WHERE fts MATCH ? ORDER BY rank LIMIT ?',(q,int(n))).fetchall()
    tot=con.execute('SELECT count(*) FROM fts WHERE fts MATCH ?',(q,)).fetchone()[0]
    print(f'{tot} matches for {term!r}; showing {len(rows)}')
    for r in rows: print(f'- [{r["anchor"]}] ({book(r["book_key"])})\n{wrap(r["s"],"    ")}')
def cmd_mantra(n):
    m=con.execute('SELECT * FROM mantras WHERE num=? OR id=?',(int(n) if str(n).isdigit() else -1,str(n).upper())).fetchone()
    if not m: sys.exit('mantra must be 1..60')
    print(f'{m["id"]} · {m["title"]}  ({m["tradition"]})  [pgr-{m["id"].lower()}]\n')
    print('  '+m['devanagari'].replace(' // ',' //\n  ')); print('  '+m['iast'].replace(' // ',' //\n  ')+'\n')
    print(wrap('Meaning: '+m['meaning'])); print(wrap('Source: '+m['source'])); print(wrap('Use: '+m['usage']))
def cmd_glossary(t):
    k=key(t)
    rows=con.execute('SELECT * FROM glossary WHERE key=? OR lower(iast)=?',(k,t.lower())).fetchall() or con.execute('SELECT * FROM glossary WHERE key LIKE ? LIMIT 10',(k+'%',)).fetchall()
    if not rows: sys.exit(f'No glossary entry for {t!r}')
    for g in rows:
        refs=g['refs'] or (('first occurs at '+g['first_occurrence']) if g['first_occurrence'] else '')
        print(f'{g["iast"]}  {g["devanagari"]}\n{wrap(g["definition"],"  ")}' + (f'\n  refs: {refs}' if refs else ''))
if __name__=='__main__':
    a=sys.argv[1:]
    if len(a)<2: print(__doc__); sys.exit(0)
    c,arg=a[0],' '.join(a[1:]) if a[0]!='search' else a[1]
    if c=='day': cmd_day(arg)
    elif c=='ref': cmd_ref(arg)
    elif c=='search': cmd_search(arg,a[2] if len(a)>2 else 10)
    elif c=='mantra': cmd_mantra(arg)
    elif c=='glossary': cmd_glossary(arg)
    else: print(__doc__)
