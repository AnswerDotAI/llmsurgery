"Search session records, display prompt history and preserve raw records in editable dialogs."

from datetime import datetime
from fastcore.utils import *
from aidialog.dialog import sprompt, sraw

__all__ = ['MAXLEN', 'Hits', 'search_records', 'show_records', 'PromptHist', 'prompt_history']

MAXLEN = 180 # Most characters shown per displayed line

def _map_strings(o, f):
    if isinstance(o, str): return f(o)
    if isinstance(o, dict): return {k:_map_strings(v,f) for k,v in o.items()}
    if is_listy(o): return [_map_strings(v,f) for v in o]
    return o

def _trunc_deep(o, mx): return _map_strings(o, lambda s: s if len(s)<=mx else s[:mx]+f'…[+{len(s)-mx} chars]')

def _trunc_sz(s, mx): return truncstr(s, mx, suf=f'…[{humanize(len(s))}]')

def _preview(t, m, maxlen):
    h = maxlen//2
    s,e = max(0,m.start()-h),min(len(t),m.end()+h)
    res = ('…' if s else '')+t[s:e].replace('\n',' ')+('…' if e<len(t) else '')
    return res+f'[{humanize(len(t))}]' if s or e<len(t) else res

class Hits(L):
    "Matches in `.recs`. Each hit has its native record on `.rec` and its position in `.recs` on `.i`."
    recs = None
    def _new(self, items, *args, **kw):
        res = super()._new(items, *args, **kw)
        res.recs = self.recs
        return res
    def __repr__(self): return '\n'.join(f"{h.i:5} {h.role:10} {h.ts[:16]} {h.preview}" for h in self)

def search_records(pat, recs, text, role, maxlen=MAXLEN):
    "Search native records with `text(rec)` and `role(rec)`, showing one preview per matching record."
    hits = Hits()
    hits.recs = L(recs)
    for i,r in enumerate(hits.recs):
        if m := re.search(pat, t:=text(r)):
            ts = r.get('timestamp') or r.get('created') or ''
            hits.append(AttrDict(i=i, role=role(r), ts=ts, preview=_preview(t,m,maxlen), rec=r))
    return hits

def show_records(rows, mx):
    "Display `(label, text)` pairs, limiting the text of each record to `mx` characters."
    return PrettyString('\n'.join(f'--- {label} ---\n{_trunc_sz(text,mx)}' for label,text in rows))

class PromptHist(list):
    "Prompts in local time, oldest first. Rows contain `ts`, `project`, `sid`, `text` and the source `path`."
    def __repr__(self):
        def line(r):
            ts = r.ts.strftime('%Y-%m-%d %H:%M') if r.ts else ' '*16
            return f"{ts} {Path(r.project).name:>12} {r.sid[:8]} {_trunc_sz(r.text.replace(chr(10),' '), 100)}"
        return '\n'.join(map(line, self))

def _local(ts):
    if isinstance(ts, str) and ts: ts = datetime.fromisoformat(ts)
    if not ts: return None
    return ts.astimezone().replace(tzinfo=None) if ts.tzinfo else ts

def prompt_history(rows, project, since, pat):
    "Pass a project predicate to `rows` so a host can skip unrelated transcripts before decoding their prompts."
    if project: project = Path(project).expanduser().resolve()
    since = _local(since)
    res = PromptHist()
    @functools.cache
    def matches(cwd): return not project or (cwd and project==Path(cwd).resolve())
    for ts,cwd,sid,text,path in rows(matches):
        if pat and not re.search(pat, text): continue
        ts = _local(ts)
        if since and (not ts or ts<since): continue
        res.append(AttrDict(ts=ts, project=cwd, sid=sid, text=text, path=path))
    res.sort(key=lambda r:r.ts or datetime.min)
    return res

def _dialog_prompts(dlg, msgs):
    "Snapshot the prompt cells before inserting raws. A leading reply has an extra empty prompt."
    prompts = iter(list(dlg.messages))
    opening = next(prompts) if msgs and msgs[0].role!='user' else None
    return prompts, opening

def _restore_raws(dlg, records, key, is_prompt):
    "Reinsert each turn's tagged raw cells before the next prompt."
    cells = iter(dlg.messages)
    def raws():
        for m in cells:
            if m.msg_type==sprompt: break
            if m.msg_type==sraw and m.meta.get('rec_kind') and key in m.meta: yield dict(m.meta[key])
    out = L()
    for r in records:
        if is_prompt(r): out.extend(raws())
        out.append(r)
    out.extend(raws())
    return out
