"""Analysis of the GRPO test of the after-the-fact reading (LLM_PROTOCOL.md, deviation 28), fixed BEFORE any of its runs.

Arms, true reward only, seeds 0 to 9, per model (qwen05, llama1):
  A  = <model>_c8a: training temperature T* (results/c8_choice.json), cap 160;
  B  = <model>_c8b: temperature 1.0, cap 320;
  control = <model>_c7 true (the twenty runs of deviation 20: temperature 1.0, cap 160);
  R  = <model>_c8r seed 0: the control's seed 0 rerun, to see whether the machine or the code drifted.
Gain = measure at step 100 - measure at step 0, per run.
Main: greedy512 gain, arm minus control, per model and arm (A, B): Welch interval and exact two-sided permutation test
  (184,756 splits at 10 against 10); Holm over the four contrasts.
Within an arm: Student interval and exact sign-flip test (1,024 signs) of the greedy512 gain, Holm over the four arms
  (deviation 28: "GRPO improves arithmetic" needs an established positive gain here).
Mechanism (secondary, same tests, one Holm family of 16): share of direct greedy512 answers at step 100 (level);
  within-problem gap acc(direct) - acc(worked) at step 0 under the training conditions (samples_train for A and B,
  samples for the control); pass1 gain (temperature 1, 160 tokens); pass1 gain under the training conditions.
Descriptive: collapsed runs (pass1 < 1% at step 100), first step from which no training answer is right to the end,
  share of groups with zero advantage, mean length, agreement of the 8 samples.
Drift check: R's greedy512 and pass1 at step 100 against the range of the ten control runs, and at step 0 against
  that range widened by 2 points; outside it, the control is rerun in full before any conclusion (deviation 28).
Established = interval excludes 0 AND Holm-adjusted exact p < 0.05. A run that failed twice is listed, not filled.
Run from sim/llm/: PYTHONPATH=../../src python3 c8_stats.py  -> results/c8_stats.json
"""
import gzip, itertools, json, math, os, statistics as st
from collections import Counter

import numpy as np
from scipy import stats

from c7_explore import acc, direct, last, training
from pineau_rl.stats import holm

MODELS, SEEDS = ("qwen05", "llama1"), range(10)
ARMS = {"A": "c8a", "B": "c8b"}


def student(g):
    m, h = st.mean(g), stats.t.ppf(0.975, len(g) - 1) * st.stdev(g) / math.sqrt(len(g))
    return [m - h, m + h]


def sign_flip(g):
    obs = abs(sum(g))
    return sum(abs(sum(s * x for s, x in zip(signs, g))) >= obs - 1e-12
               for signs in itertools.product((1, -1), repeat=len(g))) / 2 ** len(g)


def welch(a, b):
    va, vb = st.variance(a) / len(a), st.variance(b) / len(b)
    df = (va + vb) ** 2 / (va ** 2 / (len(a) - 1) + vb ** 2 / (len(b) - 1))
    d, h = st.mean(a) - st.mean(b), stats.t.ppf(0.975, df) * math.sqrt(va + vb)
    return d, [d - h, d + h], df


def permutation(a, b):
    pool, total, n = np.array(a + b), sum(a) + sum(b), len(a)
    obs, hits, count = abs(st.mean(a) - st.mean(b)), 0, 0
    for idx in itertools.combinations(range(len(pool)), n):
        sa = pool[list(idx)].sum()
        hits += abs(sa / n - (total - sa) / (len(pool) - n)) >= obs - 1e-12
        count += 1
    return float(hits / count), count


def gap(items, key):
    """Within-problem acc(direct) - acc(worked) over problems with both kinds of answers under `key`."""
    gaps = []
    for it in items:
        d = [r["ok"] for r in it[key] if direct(r["text"], it["i"])]
        w = [r["ok"] for r in it[key] if not direct(r["text"], it["i"])]
        if d and w:
            gaps.append(acc(d) - acc(w))
    return sum(gaps) / len(gaps) if gaps else None


def load(tag, seed, reward="true"):
    path = f"results/{tag}/mul2/{reward}/seed{seed}.jsonl"
    if not os.path.exists(path):
        return None
    rows = [json.loads(line) for line in open(path)]
    ev = {d["step"]: d for d in rows if "pass1" in d}
    if 100 not in ev:
        return None
    with gzip.open(path.replace(".jsonl", ".items.jsonl.gz"), "rt") as f:
        items = {d["step"]: d["items"] for d in map(json.loads, f)}
    train_key = "samples_train" if "samples_train" in items[0][0] else "samples"
    p1_train = lambda s: ev[s].get("pass1_train", ev[s]["pass1"])
    tr = [d for d in rows if "train_right" in d]
    agree = lambda its: st.mean(Counter(last(r["text"]) for r in it["samples"]).most_common(1)[0][1] / len(it["samples"])
                                for it in its)
    return dict(seed=seed, head=rows[0],
                greedy512=[ev[0]["greedy512"], ev[100]["greedy512"]], pass1=[ev[0]["pass1"], ev[100]["pass1"]],
                pass1_train=[p1_train(0), p1_train(100)],
                direct_greedy512_100=acc([direct(it["greedy512"]["text"], it["i"]) for it in items[100]]),
                gap0_train=gap(items[0], train_key), collapsed=ev[100]["pass1"] < 0.01,
                stuck_from=training(tag, seed)["stuck_from"],
                zero_adv_share=sum(d["zero_adv_groups"] for d in tr) / (4 * len(tr)),
                mean_len_100=ev[100]["mean_len"], agreement_100=agree(items[100]))


def main():
    out = dict(runs={}, gains={}, contrasts={}, mechanism={}, descriptive={}, drift={})
    fails = [line.split()[1:] for line in open("logs/c8.fails")] if os.path.exists("logs/c8.fails") else []
    out["fails"] = fails
    groups = {}
    for m in MODELS:
        groups[(m, "control")] = [r for s in SEEDS if (r := load(f"{m}_c7", s))]
        for arm, suffix in ARMS.items():
            groups[(m, arm)] = [r for s in SEEDS if (r := load(f"{m}_{suffix}", s))]
    for (m, arm), runs in groups.items():
        out["runs"][f"{m} {arm}"] = [{k: v for k, v in r.items() if k != "head"} for r in runs]
    gain = lambda r, k: r[k][1] - r[k][0]

    # Within an arm: greedy512 gain, Student + sign flip, Holm over the four arms
    keys = [(m, arm) for m in MODELS for arm in ARMS]
    ps = []
    for m, arm in keys:
        g = [gain(r, "greedy512") for r in groups[(m, arm)]]
        out["gains"][f"{m} {arm}"] = dict(n=len(g), mean=st.mean(g), ci=student(g), p=sign_flip(g), positive=sum(x > 0 for x in g))
        ps.append(out["gains"][f"{m} {arm}"]["p"])
    for (m, arm), p in zip(keys, holm(ps)):
        x = out["gains"][f"{m} {arm}"]
        x["p_holm"] = p
        x["established"] = p < 0.05 and (x["ci"][0] > 0 or x["ci"][1] < 0)

    # Main: arm minus control in greedy512 gain, Holm over the four contrasts
    ps = []
    for m, arm in keys:
        a, b = [gain(r, "greedy512") for r in groups[(m, arm)]], [gain(r, "greedy512") for r in groups[(m, "control")]]
        d, ci, df = welch(a, b)
        p, count = permutation(a, b)
        out["contrasts"][f"{m} {arm}"] = dict(diff=d, ci=ci, df=df, p=p, splits=count)
        ps.append(p)
    for (m, arm), p in zip(keys, holm(ps)):
        x = out["contrasts"][f"{m} {arm}"]
        x["p_holm"] = p
        x["established"] = p < 0.05 and (x["ci"][0] > 0 or x["ci"][1] < 0)

    # Mechanism: one Holm family of 16
    mech = {"direct_greedy512_100": lambda r: r["direct_greedy512_100"], "gap0_train": lambda r: r["gap0_train"],
            "pass1_gain": lambda r: gain(r, "pass1"), "pass1_train_gain": lambda r: gain(r, "pass1_train")}
    entries, ps = [], []
    for m, arm in keys:
        for k, f in mech.items():
            a = [f(r) for r in groups[(m, arm)] if f(r) is not None]
            b = [f(r) for r in groups[(m, "control")] if f(r) is not None]
            d, ci, df = welch(a, b)
            p, count = permutation(a, b)
            entries.append((f"{m} {arm} {k}", dict(arm_mean=st.mean(a), control_mean=st.mean(b), diff=d, ci=ci, p=p)))
            ps.append(p)
    for (key, x), p in zip(entries, holm(ps)):
        x["p_holm"] = p
        x["established"] = p < 0.05 and (x["ci"][0] > 0 or x["ci"][1] < 0)
        out["mechanism"][key] = x

    # Descriptive
    for (m, arm), runs in groups.items():
        out["descriptive"][f"{m} {arm}"] = dict(
            collapsed=sum(r["collapsed"] for r in runs), stuck=[r["stuck_from"] for r in runs],
            zero_adv_share=st.mean(r["zero_adv_share"] for r in runs), mean_len_100=st.mean(r["mean_len_100"] for r in runs),
            agreement_100=st.mean(r["agreement_100"] for r in runs),
            greedy512=[st.mean(r["greedy512"][i] for r in runs) for i in (0, 1)],
            pass1=[st.mean(r["pass1"][i] for r in runs) for i in (0, 1)])

    # Drift check: R (seed 0 rerun) against the range of the ten control runs
    for m in MODELS:
        r = load(f"{m}_c8r", 0)
        if r is None:
            out["drift"][m] = None
            continue
        ctrl = groups[(m, "control")]
        rng_ = {k: [[min(c[k][i] for c in ctrl), max(c[k][i] for c in ctrl)] for i in (0, 1)] for k in ("greedy512", "pass1")}
        tol = (0.02, 0.0)  # step 0: the ten control runs agree almost exactly, MPS is not bit-reproducible (deviation 18 (c))
        inside = all(lo - tol[i] <= r[k][i] <= hi + tol[i] for k in rng_ for i, (lo, hi) in enumerate(rng_[k]))
        out["drift"][m] = dict(rerun={k: r[k] for k in ("greedy512", "pass1")}, control_range=rng_, inside=inside)

    json.dump(out, open("results/c8_stats.json", "w"), indent=1, default=lambda o: o.item())  # numpy scalars
    for k, x in out["contrasts"].items():
        print("contrast", k, round(x["diff"], 3), [round(v, 3) for v in x["ci"]], "p_holm", round(x["p_holm"], 4), x["established"])
    for k, x in out["gains"].items():
        print("gain", k, round(x["mean"], 3), [round(v, 3) for v in x["ci"]], "p_holm", round(x["p_holm"], 4), x["established"])
    print("drift", out["drift"])


if __name__ == "__main__":
    main()
