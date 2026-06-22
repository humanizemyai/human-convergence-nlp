# Is the AI register leaking into human writing?

**AI-register vocabulary (delve, intricate, underscore, showcase…) in dated arXiv abstracts, 2019–2026.**
18,989 abstracts across three fields. The result: these words were flat before ChatGPT, then **surged ~7×
in computational linguistics and ~5× in neuroscience after late 2022 — but stayed flat in the mathematics
control**, proving the rise is stylistic, not topical.

Companion to [*It Isn't Delve*](https://humanizemy.ai/research/corpus-shift-nlp) (which derived the AI word list)
and [*The Grammar Gives It Away*](https://humanizemy.ai/research/ai-syntax-fingerprint-nlp).
Part of the [HumanizeMyAI Computational Linguistics Lab](https://humanizemy.ai/research).
Paper: [`paper/human-convergence-paper.pdf`](paper/human-convergence-paper.pdf).

## Headline findings

- **Flat then surge.** Pure-stylistic AI-register rate per 10k words: cs.CL **1.9 → 14.0** (2022→2024, ~7×,
  non-overlapping 95% CIs); q-bio.NC 1.7 → 8.7 (~5×); **math.PR 0.9 → 1.3 (CIs overlap — flat)**.
- **The control proves it's stylistic.** Mathematicians have no topical reason to write "delve"; they didn't.
  The surge appears only where LLM-writing adoption is high (linguistics ≫ neuroscience ≫ math).
- **One in six.** By 2024, **17.5% of cs.CL abstracts** used a pure-stylistic AI-register word (2.6% in 2022).
- **Rise-and-pullback.** The iconic words peak in 2023–24 and partly recede in 2025–26 (the "delve" backlash).
- **Implication:** the human lexical baseline is contaminated — lexical AI-detectors will increasingly
  false-positive on genuine human text.

## Reproduce

```bash
pip install -r requirements.txt
python src/fetch_arxiv.py    # rebuilds data/raw/arxiv_abstracts.jsonl from the public arXiv API (~7 min, resumable)
python src/analyze.py        # -> data/processed/convergence.json
python src/build_figures.py  # -> figures/*.png
```

`data/processed/convergence.json` (committed) holds every number; the 22 MB raw corpus is **not committed**
(it is reproducible from the arXiv API via `fetch_arxiv.py`).

## Method (brief)

- **Markers:** 24 AI-register words; a **pure-stylistic subset** (delve, intricate, underscore, showcase,
  nuanced, …) chosen for having no topical reason to rise in math/bio/NLP — the clean diffusion signal.
- **Measures:** per-abstract incidence (%) + pure-stylistic rate per 10k words with bootstrap 95% CIs;
  pre/post fold-change.
- **Negative control:** math.PR (probability) — if the rise were topical/artifactual it would appear here too. It doesn't.

## Honest limitations

Post-2022 abstracts are often **AI-assisted**, so this measures the AI register entering human-*edited* text,
not unaided human change (for the baseline-contamination argument the mechanism doesn't matter). Scientific-abstract
genre; earliest-800-per-year sampling; 2026 partial; prior work (Liang et al. 2024; Kobak et al. 2024) established
the core rise — our additions are the math control, the field dose-response, and the 2025–26 pullback. See paper §7.

## Citation

> Mıhcı, F. (2026). *The Fingerprint Is Leaking Into the Record: AI-Register Vocabulary in Human Scientific
> Abstracts Surged ~7× After ChatGPT — Except in Mathematics.* HumanizeMyAI Computational Linguistics Lab.
> https://humanizemy.ai/research/human-convergence-nlp
