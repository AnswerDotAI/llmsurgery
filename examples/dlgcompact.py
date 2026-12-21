#!/usr/bin/env python
"Write a one-cell compacted copy of a dialog, as `<name>-comp.ipynb`."
from fastcore.script import call_parse
from fastcore.utils import Path
from aidialog.dialog import Dialog, sraw
from aidialog.ipynb import read_ipynb, write_ipynb
from llmsurgery.compact import compact_policy, dlg2compact, len_toks

@call_parse
def main(
    fname:str,  # Dialog ipynb to compact
    user_toks:int=None,  # Prompt and note budget
    asst_toks:int=None,  # Override the separate defaults for commentary and final answers with one limit
    call_toks:int=None,  # Tool call and code budget
    result_toks:int=None,  # Tool result and code output budget
):
    "Write `fname`'s compacted text as a single raw cell in `<fname>-comp.ipynb`"
    src = Path(fname)
    d = read_ipynb(src)
    limits = dict(user_toks=user_toks, asst_toks=asst_toks, final_toks=asst_toks, call_toks=call_toks, result_toks=result_toks)
    policy = compact_policy | {k:v for k,v in limits.items() if v is not None}
    txt = dlg2compact(d, policy)
    out = src.with_name(src.stem + '-comp' + src.suffix)
    res = Dialog(name=out.stem)
    res.mk_message(txt, msg_type=sraw)
    write_ipynb(res, out)
    print(f'{out}: {len(d.messages)} messages, {len_toks(txt)} tokens')
