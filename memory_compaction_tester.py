import argparse, json, re, sys
KEY_PATTERNS = {
    "decisions": r"\b(decided|decision|choose|chosen|will use)\b",
    "files": r"[\w./-]+\.(py|js|ts|tsx|json|md|yaml|yml|toml)",
    "risks": r"\b(risk|warning|unsafe|secret|token|break|failure)\b",
    "todos": r"\b(todo|next|follow[- ]?up|fixme)\b",
}
def extract(text):
    out={k:[] for k in KEY_PATTERNS}
    for line in text.splitlines():
        low=line.lower()
        for k,pat in KEY_PATTERNS.items():
            if re.search(pat, low): out[k].append(line.strip())
    return out
def score(original, summary):
    o=extract(original); s=summary.lower(); rows=[]; kept=0; total=0
    for cat,items in o.items():
        for item in items:
            total+=1
            words=[w.lower() for w in re.findall(r"[A-Za-z0-9_./-]{4,}", item)]
            hit=any(w in s for w in words[:6])
            kept+=hit; rows.append({"category":cat,"source":item,"kept":bool(hit)})
    return {"score": round(kept/max(total,1),3), "kept":kept, "total":total, "checks":rows}
def main(argv=None):
    p=argparse.ArgumentParser(description='Test whether an agent memory summary preserved critical session facts.')
    p.add_argument('original'); p.add_argument('summary'); p.add_argument('--min-score',type=float,default=.75)
    args=p.parse_args(argv)
    result=score(open(args.original,encoding='utf-8').read(), open(args.summary,encoding='utf-8').read())
    print(json.dumps(result,indent=2,ensure_ascii=False))
    return 0 if result['score']>=args.min_score else 2
if __name__=='__main__': raise SystemExit(main())
