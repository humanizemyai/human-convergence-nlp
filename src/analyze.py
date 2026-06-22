#!/usr/bin/env python3
"""
Diffusion of AI-register vocabulary into dated human-authored scientific abstracts, 2019-2026.

Tracks "AI-register" marker words (the vocabulary that surged with ChatGPT) across three arXiv
fields over time. The key control: a PURE-STYLISTIC subset (delve, intricate, underscore, showcase,
nuanced, ...) has NO topical reason to rise in probability theory or neuroscience abstracts — so a
post-2022 surge there is stylistic diffusion, not topic drift.

Output: data/processed/convergence.json + console summary.
Usage: python src/analyze.py
"""
import json
import os
import re
import collections
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "..", "data", "raw", "arxiv_abstracts.jsonl")
OUT = os.path.join(HERE, "..", "data", "processed")
os.makedirs(OUT, exist_ok=True)

FIELDS = ["cs.CL", "math.PR", "q-bio.NC"]
YEARS = list(range(2019, 2027))

MARKERS = {
    "delve": r"delv(?:e|es|ing|ed)",
    "intricate": r"intricat(?:e|ely|ies|acy|acies)",
    "underscore": r"underscor(?:e|es|ing|ed)",
    "showcase": r"showcas(?:e|es|ing|ed)",
    "nuanced": r"nuanc(?:e|ed|es)",
    "multifaceted": r"multifaceted",
    "tapestry": r"tapestr(?:y|ies)",
    "realm": r"realms?",
    "meticulous": r"meticulous(?:ly)?",
    "delineate": r"delineat(?:e|es|ing|ed)",
    "paramount": r"paramount",
    "myriad": r"myriad",
    "pivotal": r"pivotal",
    "leverage": r"leverag(?:e|es|ing|ed)",
    "comprehensive": r"comprehensive(?:ly)?",
    "crucial": r"crucial(?:ly)?",
    "robust": r"robust(?:ness|ly)?",
    "seamless": r"seamless(?:ly)?",
    "facilitate": r"facilitat(?:e|es|ing|ed|ion)",
    "navigate": r"navigat(?:e|es|ing|ed|ion)",
    "foster": r"foster(?:s|ing|ed)?",
    "harness": r"harness(?:es|ing|ed)?",
    "encompass": r"encompass(?:es|ing|ed)?",
    "bolster": r"bolster(?:s|ing|ed)?",
}
# Words with essentially NO topical reason to rise in math/bio/NLP — the clean diffusion signal.
PURE_STYLISTIC = ["delve", "intricate", "underscore", "showcase", "nuanced", "multifaceted",
                  "tapestry", "realm", "meticulous", "delineate", "paramount", "myriad", "pivotal"]
PATT = {k: re.compile(r"\b" + v + r"\b", re.I) for k, v in MARKERS.items()}
WORD = re.compile(r"[A-Za-z][A-Za-z'\-]+")


def load():
    by = collections.defaultdict(list)
    with open(RAW, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                d = json.loads(line)
                by[(d["field"], d["year"])].append(d["abstract"])
    return by


RNG = np.random.default_rng(20260622)


def cell_stats(abstracts):
    """Per field-year: per-marker incidence (% abstracts), pure-stylistic hits/10k words (+95% CI)."""
    n = len(abstracts)
    marker_docs = collections.Counter()      # # abstracts containing marker
    per_doc_pure = np.zeros(n)               # pure-marker hits per abstract
    per_doc_words = np.zeros(n)
    for i, a in enumerate(abstracts):
        wc = len(WORD.findall(a))
        per_doc_words[i] = wc
        present = set()
        ph = 0
        for k, patt in PATT.items():
            hits = len(patt.findall(a))
            if hits:
                present.add(k)
                if k in PURE_STYLISTIC:
                    ph += hits
        per_doc_pure[i] = ph
        for k in present:
            marker_docs[k] += 1
    total_words = float(per_doc_words.sum())
    rate = 10000.0 * per_doc_pure.sum() / max(total_words, 1)
    # bootstrap CI on the ratio-of-sums (resample abstracts)
    boots = []
    for _ in range(1000):
        idx = RNG.integers(0, n, n)
        w = per_doc_words[idx].sum()
        boots.append(10000.0 * per_doc_pure[idx].sum() / max(w, 1))
    incidence = {k: round(100.0 * marker_docs.get(k, 0) / n, 2) for k in MARKERS}
    pure_any = sum(1 for a in abstracts if any(PATT[k].search(a) for k in PURE_STYLISTIC))
    return {
        "n_abstracts": n, "total_words": int(total_words),
        "incidence_pct": incidence,
        "pure_stylistic_per_10k_words": round(rate, 2),
        "pure_ci_lo": round(float(np.percentile(boots, 2.5)), 2),
        "pure_ci_hi": round(float(np.percentile(boots, 97.5)), 2),
        "pure_stylistic_any_incidence_pct": round(100.0 * pure_any / n, 2),
    }


def main():
    by = load()
    results = {f: {} for f in FIELDS}
    for f in FIELDS:
        for y in YEARS:
            abs_list = by.get((f, y), [])
            if abs_list:
                results[f][y] = cell_stats(abs_list)

    # Fold-change: post-ChatGPT (2024-2026) vs pre (2019-2021), pure-stylistic rate per field.
    fold = {}
    for f in FIELDS:
        pre = [results[f][y]["pure_stylistic_per_10k_words"] for y in (2019, 2020, 2021) if y in results[f]]
        post = [results[f][y]["pure_stylistic_per_10k_words"] for y in (2024, 2025, 2026) if y in results[f]]
        if pre and post:
            pre_m, post_m = float(np.mean(pre)), float(np.mean(post))
            fold[f] = {"pre_2019_21": round(pre_m, 2), "post_2024_26": round(post_m, 2),
                       "fold_change": round(post_m / pre_m, 2) if pre_m > 0 else None}

    out = {
        "study": "Diffusion of AI-register vocabulary into human scientific abstracts, 2019-2026",
        "data": "arXiv abstracts, 3 fields x 8 years (~18.8k abstracts); 2026 is a partial year (Jan-Jun)",
        "fields": FIELDS, "years": YEARS,
        "markers": list(MARKERS), "pure_stylistic_subset": PURE_STYLISTIC,
        "by_field_year": results,
        "fold_change_pure_stylistic": fold,
        "notes": {
            "pure_stylistic": "words with no topical reason to rise in math/bio/NLP — clean diffusion signal.",
            "incidence": "% of abstracts in that field-year containing the marker (length-robust).",
            "caveat": "Post-2022 abstracts are partly AI-ASSISTED; the rise measures diffusion of the AI "
                      "register into dated human-edited text, not spontaneous human stylistic change. "
                      "2026 partial (through June). Prior: Liang et al. 2024 (arXiv/bioRxiv word-rate rise).",
        },
    }
    with open(os.path.join(OUT, "convergence.json"), "w", encoding="utf-8") as fp:
        json.dump(out, fp, indent=2, ensure_ascii=False)
    print("Saved:", os.path.join(OUT, "convergence.json"))

    print("\n=== PURE-STYLISTIC AI-register words per 10k words, by field × year ===")
    print("field".ljust(10) + "".join(str(y).rjust(8) for y in YEARS))
    for f in FIELDS:
        row = f.ljust(10)
        for y in YEARS:
            v = results[f].get(y, {}).get("pure_stylistic_per_10k_words")
            row += (f"{v:8.1f}" if v is not None else "     n/a")
        print(row)
    print("\n=== fold-change (2024-26 vs 2019-21), pure-stylistic ===")
    for f, s in fold.items():
        print(f"  {f:9} pre={s['pre_2019_21']:.2f} -> post={s['post_2024_26']:.2f}  ({s['fold_change']}x)")
    print("\n=== 'delve' incidence (% of abstracts), by field × year ===")
    print("field".ljust(10) + "".join(str(y).rjust(8) for y in YEARS))
    for f in FIELDS:
        row = f.ljust(10)
        for y in YEARS:
            v = results[f].get(y, {}).get("incidence_pct", {}).get("delve")
            row += (f"{v:8.2f}" if v is not None else "     n/a")
        print(row)


if __name__ == "__main__":
    main()
