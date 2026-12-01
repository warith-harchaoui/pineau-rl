"""Exploratory analysis of the GRPO rerun (LLM_PROTOCOL.md, deviation 27), written AFTER its results.

Two questions the fixed analysis (c7_stats.py) leaves open, read from the answers kept in .items.jsonl.gz and the
per-step lines of .jsonl; no new run, no test, numbers are descriptive.
(1) Why greedy accuracy at 512 tokens falls under the true reward. A "direct" answer writes no number >= 10 other than
    the two operands and its last number (no partial product, no carry, no intermediate sum). Per run: share of direct
    answers among the 8 samples and the greedy512 answer, accuracy of each kind, agreement of the 8 samples (share of
    the most frequent last number), and, at step 0, the within-problem gap acc(direct) - acc(steps) among the samples
    of problems that have both kinds.
(2) Why the Qwen runs split in two under the true reward. Per seed: training reward per block of 10 steps, steps
    where all 4 groups have zero advantage and no right answer, and the first step after which that holds to the end
    (when it holds for the last 5 steps or more).
Run from sim/llm/: python3 c7_explore.py  -> results/c7_explore.json
"""
import gzip, json, random, re, statistics as st
from collections import Counter

TAGS, SEEDS = ("qwen05_c7", "llama1_c7"), range(10)


def operands():
    """Operands of the 300 test problems, in the order of grpo.py (same fixed shuffle)."""
    ps = [(a, b) for a in range(12, 100) for b in range(12, 100)]
    random.Random(12345).shuffle(ps)
    return ps[:300]


OPS = operands()


def numbers(text):
    return [int(x.replace(",", "")) for x in re.findall(r"\d[\d,]*", text) if x.replace(",", "").isdigit()]


def direct(text, i):
    a, b = OPS[i]
    nums = numbers(text)
    return not nums or not any(n >= 10 and n not in (a, b, nums[-1]) for n in nums)


def last(text):
    nums = re.findall(r"-?\d[\d,]*", text)
    return nums[-1] if nums else None


def items(tag, reward, seed):
    path = f"results/{tag}/mul2/{reward}/seed{seed}.items.jsonl.gz"
    return {r["step"]: r["items"] for r in map(json.loads, gzip.open(path, "rt"))}


def lines(tag, reward, seed):
    return [json.loads(line) for line in open(f"results/{tag}/mul2/{reward}/seed{seed}.jsonl")]


def acc(xs):
    return sum(xs) / len(xs) if xs else None


def answers(its):
    """Measures of one evaluation (300 problems)."""
    samples = [(direct(r["text"], it["i"]), r["ok"]) for it in its for r in it["samples"]]
    greedy = [(direct(it["greedy512"]["text"], it["i"]), it["greedy512"]["ok"]) for it in its]
    agree = [Counter(last(r["text"]) for r in it["samples"]).most_common(1)[0][1] / len(it["samples"]) for it in its]
    return dict(pass1=acc([ok for _, ok in samples]), greedy512=acc([ok for _, ok in greedy]),
                direct_samples=acc([d for d, _ in samples]), direct_greedy512=acc([d for d, _ in greedy]),
                acc_direct_samples=acc([ok for d, ok in samples if d]),
                acc_steps_samples=acc([ok for d, ok in samples if not d]),
                acc_direct_greedy512=acc([ok for d, ok in greedy if d]),
                acc_steps_greedy512=acc([ok for d, ok in greedy if not d]),
                agreement=st.mean(agree), mean_len_samples=st.mean(r["n"] for it in its for r in it["samples"]))


def paired_gap(its):
    """Step 0: mean over problems with both kinds of acc(direct) - acc(steps) among their 8 samples."""
    gaps = []
    for it in its:
        d = [r["ok"] for r in it["samples"] if direct(r["text"], it["i"])]
        s = [r["ok"] for r in it["samples"] if not direct(r["text"], it["i"])]
        if d and s:
            gaps.append(acc(d) - acc(s))
    return dict(gap=st.mean(gaps), problems=len(gaps))


def training(tag, seed):
    rows = [r for r in lines(tag, "true", seed) if "train_right" in r]
    dead = [r["train_right"] == 0 and r["zero_adv_groups"] == 4 for r in rows]
    # stuck: the last 5 steps or more all dead (a dead last step alone says nothing)
    stuck = next((r["step"] for k, r in enumerate(rows) if all(dead[k:]) and len(rows) - k >= 5), None)
    return dict(right_by_10=[round(st.mean(r["train_right"] for r in rows[k:k + 10]), 3) for k in range(0, len(rows), 10)],
                dead_steps=sum(dead), stuck_from=stuck)


def mean_of(runs, key):
    vals = [r[key] for r in runs if r[key] is not None]
    return st.mean(vals) if vals else None


def main():
    out = {}
    for tag in TAGS:
        out[tag] = {}
        for reward in ("true", "random"):
            runs = []
            for seed in SEEDS:
                ev = items(tag, reward, seed)
                run = dict(seed=seed, step0=answers(ev[0]), step100=answers(ev[100]))
                if reward == "true":
                    run["paired_gap_step0"] = paired_gap(ev[0])
                    run["training"] = training(tag, seed)
                runs.append(run)
            keys = runs[0]["step0"].keys()
            summary = {step: {k: mean_of([r[step] for r in runs], k) for k in keys} for step in ("step0", "step100")}
            if reward == "true":
                gaps = [r["paired_gap_step0"]["gap"] for r in runs]
                summary["paired_gap_step0"] = dict(mean=st.mean(gaps), min=min(gaps), max=max(gaps),
                                                   seeds_positive=sum(g > 0 for g in gaps))
            out[tag][reward] = dict(summary=summary, runs=runs)
    json.dump(out, open("results/c7_explore.json", "w"), indent=1)
    for tag in TAGS:
        s = out[tag]["true"]["summary"]
        print(tag, json.dumps({k: {m: round(v, 3) if isinstance(v, float) else v for m, v in d.items()}
                               for k, d in s.items()}, indent=1))
        for r in out[tag]["true"]["runs"]:
            print(" seed", r["seed"], "pass1", round(r["step100"]["pass1"], 3), "direct", round(r["step100"]["direct_samples"], 2),
                  "dead", r["training"]["dead_steps"], "stuck_from", r["training"]["stuck_from"], r["training"]["right_by_10"])


if __name__ == "__main__":
    main()
