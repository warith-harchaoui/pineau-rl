"""Step 1 of LLM_PROTOCOL.md, deviation 28: the pilot on the held-out split, and the rule that picks T*, fixed BEFORE it ran.

Reads results/{qwen05_c8,llama1_c8}/pilot_temp.items.jsonl.gz (grpo.py --c7 --pilot-temp: base model, ALL[300:450],
8 answers per problem at each condition). Per model and condition: pass1, cut-off share, share of direct answers (the
definition of c7_explore.py, unchanged), within-problem gap acc(direct) - acc(worked) over problems with both kinds,
share of groups of 8 with a uniform reward (8 right or 8 wrong: no gradient).
Rule: T* is the highest of 0.7, 0.5 and 0.3 where, for BOTH models, the gap at 160 tokens is <= 0 and the uniform
groups stay under 85%; if none qualifies, T* = 0.5. Written to results/c8_choice.json, which c8.sh reads.
Run from sim/llm/: python3 c8_pilot.py
"""
import gzip, json

from c7_explore import acc, numbers

TAGS = ("qwen05_c8", "llama1_c8")
CANDIDATES, FALLBACK, MAX_UNIFORM = (0.7, 0.5, 0.3), 0.5, 0.85


def pilot_ops():
    """Operands of the pilot split ALL[300:450], in the order of grpo.py."""
    import random
    ps = [(a, b) for a in range(12, 100) for b in range(12, 100)]
    random.Random(12345).shuffle(ps)
    return ps[300:450]


def measures(items, key, ops):
    rows = [(it["i"], r) for it in items for r in it[key]]
    kind = lambda i, r: direct_pilot(r["text"], ops[i])
    gaps = []
    for it in items:
        d = [r["ok"] for r in it[key] if kind(it["i"], r)]
        w = [r["ok"] for r in it[key] if not kind(it["i"], r)]
        if d and w:
            gaps.append(acc(d) - acc(w))
    uniform = [len({r["ok"] for r in it[key]}) == 1 for it in items]
    return dict(pass1=acc([r["ok"] for _, r in rows]), cut=acc([r["cut"] for _, r in rows]),
                direct=acc([kind(i, r) for i, r in rows]), gap=sum(gaps) / len(gaps) if gaps else None,
                gap_problems=len(gaps), uniform_groups=acc(uniform), mean_len=acc([r["n"] for _, r in rows]))


def direct_pilot(text, op):
    """c7_explore.direct, with the operands of a pilot problem instead of a test problem."""
    a, b = op
    nums = numbers(text)
    return not nums or not any(n >= 10 and n not in (a, b, nums[-1]) for n in nums)


def main():
    ops = pilot_ops()
    out = {}
    for tag in TAGS:
        items = [json.loads(line) for line in gzip.open(f"results/{tag}/pilot_temp.items.jsonl.gz", "rt")]
        keys = [k for k in items[0] if k != "i"]
        out[tag] = {k: measures(items, k, ops) for k in keys}
    ok = lambda t: all(out[tag][f"T{t}_cap160"]["gap"] is not None and out[tag][f"T{t}_cap160"]["gap"] <= 0
                       and out[tag][f"T{t}_cap160"]["uniform_groups"] < MAX_UNIFORM for tag in TAGS)
    chosen = next((t for t in CANDIDATES if ok(t)), None)
    out["choice"] = dict(temp=chosen if chosen is not None else FALLBACK, by_rule=chosen is not None,
                         rule="highest of 0.7, 0.5, 0.3 with gap <= 0 and uniform groups < 85% for both models; else 0.5")
    json.dump(out, open("results/c8_choice.json", "w"), indent=1)
    for tag in TAGS:
        for k, m in out[tag].items():
            print(tag, k, {a: round(v, 3) if isinstance(v, float) else v for a, v in m.items()})
    print("T* =", out["choice"]["temp"], "(by the rule)" if chosen is not None else "(fallback)")


if __name__ == "__main__":
    main()
