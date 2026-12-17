#!/usr/bin/env python3
"""Emit a compact Node.js CSV deduplicator as entry.txt.

The judged artifact is the Node source below: it reads every
/input/<id>.in file and writes /output/<id>.out with the header
first and later exact-duplicate data rows removed.
"""
import json
import os
from pathlib import Path

ENTRY = r"""// One pass + hash Set: avg O(bytes), no O(n^2) scan/regex; sync I/O, join once.
import{readdirSync as rd,readFileSync as rf,writeFileSync as wf,mkdirSync as mk}from'node:fs';
mk('/output',{recursive:true});
let files=[];try{files=rd('/input')}catch{}
for(const f of files){if(!f.endsWith('.in'))continue;
 let s=rf('/input/'+f,'utf8');if(s.charCodeAt(0)===65279)s=s.slice(1);
 const o='/output/'+f.slice(0,-3)+'.out';
 if(!s){wf(o,'');continue}
 const tail=s.endsWith('\n'),a=s.split('\n');if(tail)a.pop();
 const strip=r=>r.endsWith('\r')?r.slice(0,-1):r; // CRLF -> LF
 const seen=new Set(),kept=[strip(a[0])]; // header first, not in seen
 for(let i=1;i<a.length;i++){const r=strip(a[i]);
  if(!r.includes(','))kept.push(r); // no-comma/blank: keep verbatim
  else if(!seen.has(r)){seen.add(r);kept.push(r)}} // first wins, order kept
 wf(o,kept.join('\n')+(tail?'\n':''));
}
"""


def output_dirs():
    dirs = []
    base = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if base:
        dirs.append(Path(base) / "output")
    dirs.append(Path("/output"))
    unique = []
    for d in dirs:
        if d not in unique:
            unique.append(d)
    return unique


def main():
    dossier = {
        "title": "Fastest CSV Dedupe Sprint in Node",
        "bounty": "https://make.fun/bounty/"
        "u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96",
        "entry": "entry.txt",
        "entry_chars": len(ENTRY),
        "runtime": "Node.js (main.mjs), no network, no dependencies",
        "approach": "single pass, hash Set of exact data rows, "
        "first occurrence and original order kept",
        "complexity": "average O(total bytes) time, "
        "O(unique rows) extra memory",
        "edge_cases": [
            "header kept first and not seeded into the seen set",
            "no-comma and blank lines kept verbatim",
            "trailing newline preserved, not treated as a blank row",
            "CRLF normalised to LF; UTF-8 BOM dropped",
            "empty file -> empty output; header-only file unchanged",
            "exact match only: spaces are significant, no trimming",
        ],
    }
    written = []
    errors = []
    for d in output_dirs():
        try:
            d.mkdir(parents=True, exist_ok=True)
            (d / "entry.txt").write_text(ENTRY, encoding="utf-8")
            (d / "dossier.json").write_text(
                json.dumps(dossier, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
            written.append(str(d))
        except OSError as exc:
            errors.append(f"{d}: {exc}")
    if not written:
        raise SystemExit("no output directory writable: " + "; ".join(errors))
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
